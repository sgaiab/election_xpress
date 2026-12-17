"""Collecte RSS : interroge une fois chaque flux de config/sources.json (rss.flux) et garde les éléments nouveaux.

À lancer à intervalle régulier (toutes les 10 minutes, par une tâche planifiée du VPS) pendant les
fenêtres de 2027. Les flux RSS ne sont pas archivés : ce qui n'est pas capté le jour même est perdu.

Ce qui est gardé, pour chaque élément nouveau (jamais le texte complet de l'article) :
média, flux, type de flux, titre, résumé tronqué, lien, identifiant, date du flux, heure de la
première collecte. Écrit dans donnees/rss/AAAA-MM-JJ.jsonl (jour de la collecte, UTC).

Trace de chaque interrogation dans donnees/rss/manifeste/AAAA-MM-JJ.jsonl : flux, heure, statut
HTTP, empreinte SHA-256 et taille de la réponse, nombre d'éléments, nombre de nouveaux. La réponse
brute n'est pas gardée (trop volumineuse à cette fréquence) : l'empreinte prouve seulement ce qui a
été reçu.

Plans de site (« format »: « sitemap ») : pour les sites de candidats et de partis sans flux RSS, on
lit le plan du site (sitemap.xml) qu'ils publient pour les robots, jamais les pages. Titre tiré de
l'adresse (même règle que GDELT), date = « lastmod » du plan s'il y en a une, sinon heure de la
première collecte. Plans « Google Actualités » (médias) : titre et date de publication donnés par le
plan lui-même. Au tout premier relevé d'un plan, toutes les pages déjà présentes sont marquées
« anterieur_collecte » : leur date de première collecte ne dit rien de leur date de publication, elles
ne servent à aucune datation. « filtre » (facultatif) ne garde que les adresses qui contiennent ce
texte (par exemple « /actualites/ ») ; « intervalle_minutes » (facultatif) espace les relevés d'un
plan volumineux (relevé seulement quand l'heure UTC, en minutes depuis minuit, tombe dans la
première tranche de 10 minutes de l'intervalle).

Sections : « presse » (rss.flux, sortie donnees/rss) et « sites » (sites_politiques.flux, sortie
donnees/sites) : sites des candidats déclarés et des partis qui les soutiennent officiellement.

Exemples (depuis le dossier election_xpress) :
  py -3 -m electionxpress.collecte_rss            # une interrogation de tous les flux
  py -3 -m electionxpress.collecte_rss --essai     # affiche le résultat, n'écrit rien
  py -3 -m electionxpress.collecte_rss --medias lefigaro.fr,francetvinfo.fr --sortie donnees/rss_pc
      # seulement ces médias, dans un dossier à part (complément depuis le PC pour les flux qui
      # refusent l'accès depuis le VPS ; fusion ensuite par le lien de l'article)
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
import time
import urllib.error
import urllib.request
from pathlib import Path

from . import config
from .sources.base import clean_html
from .sources.gdelt import url_words
from .sources.rss import parse_feed
from .sources.sitemap import parse_sitemap

USER_AGENT = "election_xpress-recherche/0.1"
ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "donnees" / "rss"
SECTIONS = {"presse": ("rss", ROOT / "donnees" / "rss"), "sites": ("sites_politiques", ROOT / "donnees" / "sites")}
_TICK = 10  # minutes entre deux lancements de la tâche planifiée


def _fetch(url: str, timeout: int = 60) -> tuple[int, bytes]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read(10_000_000)
    except urllib.error.HTTPError as e:
        return e.code, b""
    except (urllib.error.URLError, TimeoutError, ConnectionError, OSError):
        return 0, b""


def _key(feed_url: str, item: dict) -> str:
    """Identité d'un élément : son lien (ou guid) ; à défaut, empreinte de son titre, propre au flux."""
    ident = (item.get("link") or item.get("guid") or "").strip()
    if not ident:
        ident = feed_url + "|" + hashlib.sha256((item.get("title") or "").encode()).hexdigest()
    return ident


def _load_seen(path: Path) -> set[str]:
    return set(path.read_text(encoding="utf-8").splitlines()) if path.exists() else set()


def _due(f: dict, now: _dt.datetime) -> bool:
    every = f.get("intervalle_minutes")
    return not every or (now.hour * 60 + now.minute) % every < _TICK


def _sitemap_items(data: bytes, f: dict) -> list[dict]:
    kind, entries = parse_sitemap(data)
    if kind != "urlset":
        raise ValueError("index de plans : indiquer dans la configuration le plan qui liste les pages")
    filt = f.get("filtre")
    return [{"link": e["loc"], "title": e["titre"] or " ".join(url_words(e["loc"])),
             "date": e["publication"] or e["lastmod"], "_titre_source": "plan" if e["titre"] else "adresse"}
            for e in entries if not filt or filt in e["loc"]]


_PREFIX = re.compile(rb"<([A-Za-z_][\w.-]*):[A-Za-z_]")


def _declare_prefixes(data: bytes) -> bytes:
    """Flux dont un préfixe d'espace de noms n'est pas déclaré (ex. « media: » chez republicains.fr) :
    déclare les préfixes manquants sur l'élément racine, sans rien changer d'autre."""
    used = set(_PREFIX.findall(data)) - {b"xml"}
    m = re.search(rb"<(rss|feed|rdf:RDF)\b", data)
    if not m:
        return data
    head = data[m.start():data.index(b">", m.start())]
    missing = [u for u in used if b"xmlns:" + u + b"=" not in head]
    decl = b"".join(b' xmlns:' + u + b'="urn:election-xpress:prefixe-non-declare:' + u + b'"' for u in missing)
    return data[:m.end()] + decl + data[m.end():]


_URL_BLOCK = re.compile(rb"<url>(.*?)</url>", re.S)


def _salvage_sitemap(data: bytes) -> bytes:
    """Plan de site tronqué ou mal formé : ne garde que les blocs <url> complets."""
    blocks = _URL_BLOCK.findall(data)
    return (b'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            + b"".join(b"<url>" + x + b"</url>" for x in blocks) + b"</urlset>")


def _read_items(data: bytes, f: dict, rec: dict) -> list[dict]:
    is_sitemap = f.get("format") == "sitemap"
    try:
        return _sitemap_items(data, f) if is_sitemap else parse_feed(data)[1]
    except ET.ParseError as e:
        first = f"{type(e).__name__}: {str(e)[:80]}"
    repaired = _salvage_sitemap(data) if is_sitemap else _declare_prefixes(data)
    items = _sitemap_items(repaired, f) if is_sitemap else parse_feed(repaired)[1]
    rec["avertissement"] = (f"réponse mal formée ({first}) ; "
                            + ("blocs <url> complets gardés" if is_sitemap else "préfixes non déclarés ajoutés"))
    return items


def poll(feeds: list[dict], out_dir: Path, max_chars: int, fetch=_fetch, now=None, write: bool = True,
         force: bool = False) -> dict:
    now = now or _dt.datetime.now(_dt.timezone.utc)
    stamp = now.isoformat(timespec="seconds")
    day = now.strftime("%Y-%m-%d")
    seen_path = out_dir / "vus.txt"
    seen = _load_seen(seen_path)
    init_path = out_dir / "plans_initialises.txt"
    initialised = _load_seen(init_path)
    new_rows, manifest, new_keys, new_init = [], [], [], []
    feeds = [f for f in feeds if force or _due(f, now)]
    for f in feeds:
        is_sitemap = f.get("format") == "sitemap"
        status, data = fetch(f["url"])
        rec = {"flux": f["url"], "media": f["media"], "heure": stamp, "statut": status,
               "sha256": hashlib.sha256(data).hexdigest() if data else None, "octets": len(data)}
        items = []
        if status == 200 and data:
            try:
                items = _read_items(data, f, rec)
            except Exception as e:  # flux illisible : noté, la collecte continue
                rec["erreur"] = f"{type(e).__name__}: {str(e)[:80]}"
        first_sitemap_read = is_sitemap and "erreur" not in rec and status == 200 and f["url"] not in initialised
        if first_sitemap_read:
            initialised.add(f["url"])
            new_init.append(f["url"])
        nouveaux = 0
        for it in items:
            k = _key(f["url"], it)
            if k in seen:
                continue
            seen.add(k)
            new_keys.append(k)
            nouveaux += 1
            row = {
                "media": f["media"], "flux": f["url"], "type": f.get("type", ""),
                "titre": clean_html(it.get("title")), "resume": clean_html(it.get("summary"))[:max_chars],
                "lien": (it.get("link") or "").strip(), "guid": (it.get("guid") or "").strip(),
                "date": (it.get("date") or "").strip(), "vu_le": stamp,
            }
            if is_sitemap:
                row["format"] = "sitemap"
                row["titre_source"] = it.get("_titre_source", "adresse")
                if first_sitemap_read:
                    row["anterieur_collecte"] = True
            for k in ("candidat", "organisation"):
                if k in f:
                    row[k] = f[k]
            new_rows.append(row)
        rec.update(elements=len(items), nouveaux=nouveaux)
        manifest.append(rec)
    if write:
        (out_dir / "manifeste").mkdir(parents=True, exist_ok=True)
        with (out_dir / f"{day}.jsonl").open("a", encoding="utf-8", newline="\n") as fh:
            for r in new_rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        with (out_dir / "manifeste" / f"{day}.jsonl").open("a", encoding="utf-8", newline="\n") as fh:
            for r in manifest:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        with seen_path.open("a", encoding="utf-8", newline="\n") as fh:
            for k in new_keys:
                fh.write(k + "\n")
        if new_init:
            with init_path.open("a", encoding="utf-8", newline="\n") as fh:
                for u in new_init:
                    fh.write(u + "\n")
    return {"heure": stamp, "flux": len(feeds), "en_echec": sum(1 for m in manifest if m["statut"] != 200 or "erreur" in m),
            "nouveaux": len(new_rows), "detail": manifest}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="collecte_rss", description=__doc__.split("\n\n")[0])
    ap.add_argument("--section", choices=sorted(SECTIONS), default="presse")
    ap.add_argument("--sortie", help="dossier de sortie (par défaut : celui de la section)")
    ap.add_argument("--tout", action="store_true", help="ignore « intervalle_minutes » et relève tous les flux")
    ap.add_argument("--essai", action="store_true", help="interroge les flux et affiche le résultat sans rien écrire")
    ap.add_argument("--medias", help="liste de médias séparés par des virgules (par défaut : tous)")
    a = ap.parse_args(argv)
    key, default_out = SECTIONS[a.section]
    cfg = config.load_bundle(config.DEFAULT_CONFIG_DIR)["sources"][key]
    out = Path(a.sortie) if a.sortie else default_out
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    feeds = cfg["flux"]
    if a.medias:
        wanted = {m.strip() for m in a.medias.split(",") if m.strip()}
        unknown = wanted - {f["media"] for f in feeds}
        if unknown:
            sys.exit(f"médias inconnus : {', '.join(sorted(unknown))}")
        feeds = [f for f in feeds if f["media"] in wanted]
    res = poll(feeds, out, cfg.get("summary_max_chars", 600), write=not a.essai, force=a.tout or a.essai)
    res["duree_s"] = round(time.time() - t0, 1)
    if not a.essai:
        res.pop("detail")
    print(json.dumps(res, ensure_ascii=False, indent=None if not a.essai else 1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
