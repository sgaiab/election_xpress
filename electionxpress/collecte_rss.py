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
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from . import config
from .sources.base import clean_html
from .sources.rss import parse_feed

USER_AGENT = "election_xpress-recherche/0.1"
ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "donnees" / "rss"


def _fetch(url: str, timeout: int = 30) -> tuple[int, bytes]:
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


def poll(feeds: list[dict], out_dir: Path, max_chars: int, fetch=_fetch, now=None, write: bool = True) -> dict:
    now = now or _dt.datetime.now(_dt.timezone.utc)
    stamp = now.isoformat(timespec="seconds")
    day = now.strftime("%Y-%m-%d")
    seen_path = out_dir / "vus.txt"
    seen = _load_seen(seen_path)
    new_rows, manifest, new_keys = [], [], []
    for f in feeds:
        status, data = fetch(f["url"])
        rec = {"flux": f["url"], "media": f["media"], "heure": stamp, "statut": status,
               "sha256": hashlib.sha256(data).hexdigest() if data else None, "octets": len(data)}
        items = []
        if status == 200 and data:
            try:
                _, items = parse_feed(data)
            except Exception as e:  # flux illisible : noté, la collecte continue
                rec["erreur"] = f"{type(e).__name__}: {str(e)[:80]}"
        nouveaux = 0
        for it in items:
            k = _key(f["url"], it)
            if k in seen:
                continue
            seen.add(k)
            new_keys.append(k)
            nouveaux += 1
            new_rows.append({
                "media": f["media"], "flux": f["url"], "type": f.get("type", ""),
                "titre": clean_html(it.get("title")), "resume": clean_html(it.get("summary"))[:max_chars],
                "lien": (it.get("link") or "").strip(), "guid": (it.get("guid") or "").strip(),
                "date": (it.get("date") or "").strip(), "vu_le": stamp,
            })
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
    return {"heure": stamp, "flux": len(feeds), "en_echec": sum(1 for m in manifest if m["statut"] != 200 or "erreur" in m),
            "nouveaux": len(new_rows), "detail": manifest}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="collecte_rss", description=__doc__.split("\n\n")[0])
    ap.add_argument("--sortie", default=str(DEFAULT_OUT))
    ap.add_argument("--essai", action="store_true", help="interroge les flux et affiche le résultat sans rien écrire")
    ap.add_argument("--medias", help="liste de médias séparés par des virgules (par défaut : tous)")
    a = ap.parse_args(argv)
    cfg = config.load_bundle(config.DEFAULT_CONFIG_DIR)["sources"]["rss"]
    out = Path(a.sortie)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    feeds = cfg["flux"]
    if a.medias:
        wanted = {m.strip() for m in a.medias.split(",") if m.strip()}
        unknown = wanted - {f["media"] for f in feeds}
        if unknown:
            sys.exit(f"médias inconnus : {', '.join(sorted(unknown))}")
        feeds = [f for f in feeds if f["media"] in wanted]
    res = poll(feeds, out, cfg.get("summary_max_chars", 600), write=not a.essai)
    res["duree_s"] = round(time.time() - t0, 1)
    if not a.essai:
        res.pop("detail")
    print(json.dumps(res, ensure_ascii=False, indent=None if not a.essai else 1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
