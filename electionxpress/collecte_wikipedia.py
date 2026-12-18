"""Collecte des consultations de pages Wikipédia (API officielle de Wikimedia, gratuite, sans compte).

Mesure l'attention du public, jour par jour, avec la même mesure pour 2017, 2022 et 2027
(les données existent depuis juillet 2015). Elle ne dit rien de l'opinion : une page très
consultée peut l'être par adhésion ou par rejet.

Pages suivies (config/sources.json, section « wikipedia »), même règle pour tous :
- la page de chaque candidat de l'élection, titre « Prénom Nom » tiré de config/lexicons.json ;
- la page de chaque parti de la liste ;
- une page par thème, choisie avant de regarder les chiffres ;
- la page de l'élection elle-même.

Les renvois comptent : une page renommée (« La République en marche » devenue « Renaissance »)
garde ses anciennes consultations sous l'ancien titre, devenu un renvoi. Pour chaque page, on
additionne donc les consultations de la page et de tous ses renvois actuels. La liste des renvois
est celle du jour de la collecte ; elle est enregistrée avec les données.

Période : de « jours_avant_F1 » jours avant F1 jusqu'à la fin de F3, pour disposer d'un niveau
habituel avant la campagne.

Exemples (depuis le dossier election_xpress) :
  py -3 -m electionxpress.collecte_wikipedia --election 2017
  py -3 -m electionxpress.collecte_wikipedia --election 2017 --essai    # résout les titres seulement
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from . import config
from .windows import compute_windows

USER_AGENT = "election_xpress-recherche/0.1"
ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "donnees" / "wikipedia"
ACTION_API = "https://{projet}/w/api.php"
PAGEVIEWS = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/{projet}/all-access/{agent}/"
             "{titre}/daily/{debut}/{fin}")


def _get(url: str, tries: int = 6) -> tuple[int, bytes]:
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, b""
            last = e
            if e.code == 429:  # trop de requêtes : on attend ce que l'API demande, ou plus longtemps
                wait = e.headers.get("Retry-After") if e.headers else None
                time.sleep(float(wait) if wait and wait.isdigit() else 15 * (k + 1))
                continue
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last = e
        time.sleep(2 ** k * 2)
    raise RuntimeError(f"échec après {tries} essais : {url} ({last})")


def pages_for(election: str, wcfg: dict, lexicons: dict) -> list[dict]:
    """Liste (groupe, clé, titre demandé) des pages suivies pour une élection."""
    out = []
    for c in lexicons["masking"]["candidates"].get(election, []):
        first, last = c.split("|")[:2]
        out.append({"groupe": "candidat", "cle": c, "titre": f"{first} {last}"})
    for p in wcfg["pages"]["partis"]:
        out.append({"groupe": "parti", "cle": p, "titre": p})
    for tid, titles in wcfg["pages"]["themes"].items():
        for t in titles:
            out.append({"groupe": "theme", "cle": tid, "titre": t})
    elec = wcfg["pages"]["election"].get(election)
    if elec:
        out.append({"groupe": "election", "cle": election, "titre": elec})
    return out


def resolve(titles: list[str], projet: str, get=_get) -> dict[str, dict]:
    """Titre demandé -> {canonique, renvois, statut} ; statut : ok, manquante, homonymie."""
    res = {}
    for i in range(0, len(titles), 40):
        chunk = titles[i:i + 40]
        q = urllib.parse.urlencode({"action": "query", "format": "json", "redirects": 1, "prop": "pageprops|redirects",
                                    "ppprop": "disambiguation", "rdlimit": "max", "titles": "|".join(chunk)})
        _, data = get(ACTION_API.format(projet=projet) + "?" + q)
        d = json.loads(data)["query"]
        norm = {n["from"]: n["to"] for n in d.get("normalized", [])}
        redir = {r["from"]: r["to"] for r in d.get("redirects", [])}
        pages = {p["title"]: p for p in d["pages"].values()}
        for t in chunk:
            canon = redir.get(norm.get(t, t), norm.get(t, t))
            p = pages.get(canon, {})
            statut = "manquante" if "missing" in p else ("homonymie" if "pageprops" in p else "ok")
            res[t] = {"canonique": canon, "renvois": sorted(r["title"] for r in p.get("redirects", [])), "statut": statut}
    return res


def daily_views(title: str, start: _dt.date, end: _dt.date, projet: str, agent: str, get=_get) -> tuple[dict[str, int], dict]:
    url = PAGEVIEWS.format(projet=projet.replace(".org", ""), agent=agent, titre=urllib.parse.quote(title.replace(" ", "_"), safe=""),
                           debut=start.strftime("%Y%m%d"), fin=end.strftime("%Y%m%d"))
    status, data = get(url)
    trace = {"url": url, "statut": status, "sha256": hashlib.sha256(data).hexdigest() if data else None}
    if status != 200:
        return {}, trace
    return {it["timestamp"][:8]: int(it["views"]) for it in json.loads(data)["items"]}, trace


def collect(election: str, bundle: dict, out_dir: Path, get=_get, pause: float = 0.5, log=print, today: _dt.date | None = None) -> dict:
    wcfg = bundle["sources"]["wikipedia"]
    projet, agent = wcfg["projet"], wcfg.get("agent", "user")
    wins = [w for w in compute_windows(bundle["elections"]) if w.election == election]
    if not wins:
        raise ValueError(f"élection inconnue : {election}")
    start = min(w.start for w in wins) - _dt.timedelta(days=wcfg.get("jours_avant_F1", 90))
    end = max(w.end for w in wins)
    # Élection en cours : on s'arrête à la veille (dernier jour publié), jamais de zéros pour des jours à venir
    today = today or _dt.datetime.now(_dt.timezone.utc).date()
    end = min(end, today - _dt.timedelta(days=1))
    pages = pages_for(election, wcfg, bundle["lexicons"])
    resolved = resolve([p["titre"] for p in pages], projet, get=get)
    out = out_dir / election
    out.mkdir(parents=True, exist_ok=True)
    now = _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")
    traces, rows, missing = [], [], []
    for p in pages:
        r = resolved[p["titre"]]
        if r["statut"] != "ok":
            missing.append({**p, "statut": r["statut"]})
            continue
        canon, own = daily_views(r["canonique"], start, end, projet, agent, get=get)
        traces.append({**own, "page": r["canonique"], "role": "page"})
        by_redirect: dict[str, int] = {}
        for red in r["renvois"]:
            v, t = daily_views(red, start, end, projet, agent, get=get)
            traces.append({**t, "page": red, "role": "renvoi"})
            for day, n in v.items():
                by_redirect[day] = by_redirect.get(day, 0) + n
            time.sleep(pause)
        day = start
        while day <= end:
            k = day.strftime("%Y%m%d")
            a, b = canon.get(k, 0), by_redirect.get(k, 0)
            rows.append({"groupe": p["groupe"], "cle": p["cle"], "page": r["canonique"], "jour": day.isoformat(),
                         "vues_page": a, "vues_renvois": b, "vues": a + b})
            day += _dt.timedelta(days=1)
        time.sleep(pause)
    (out / "vues.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in rows), encoding="utf-8")
    (out / "pages_resolues.json").write_text(json.dumps({"recupere_le": now, "periode": [start.isoformat(), end.isoformat()],
                                                         "pages": pages, "resolution": resolved, "non_suivies": missing},
                                                        ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "manifeste.jsonl").write_text("".join(json.dumps({**t, "recupere_le": now}, ensure_ascii=False) + "\n" for t in traces),
                                         encoding="utf-8")
    stats = {"election": election, "periode": [start.isoformat(), end.isoformat()], "pages": len(pages) - len(missing),
             "non_suivies": len(missing), "requetes": len(traces), "jours": (end - start).days + 1, "lignes": len(rows)}
    log(json.dumps(stats, ensure_ascii=False))
    return stats


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="collecte_wikipedia", description=__doc__.split("\n\n")[0])
    ap.add_argument("--election", required=True)
    ap.add_argument("--sortie", default=str(DEFAULT_OUT))
    ap.add_argument("--essai", action="store_true", help="résout les titres et affiche le résultat, sans collecter")
    a = ap.parse_args(argv)
    bundle = config.load_bundle(config.DEFAULT_CONFIG_DIR)
    if a.essai:
        wcfg = bundle["sources"]["wikipedia"]
        pages = pages_for(a.election, wcfg, bundle["lexicons"])
        res = resolve([p["titre"] for p in pages], wcfg["projet"])
        for p in pages:
            r = res[p["titre"]]
            print(f"{p['groupe']:<9} {p['titre']} -> {r['canonique']} | {r['statut']} | {len(r['renvois'])} renvois")
        return 0
    collect(a.election, bundle, Path(a.sortie))
    return 0


if __name__ == "__main__":
    sys.exit(main())
