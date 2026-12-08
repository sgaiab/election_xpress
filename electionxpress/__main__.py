"""Ligne de commande. Exemples (depuis le dossier election_xpress) :

  python -m electionxpress fenetres
  python -m electionxpress figer --raison "première version validée"
  python -m electionxpress ingerer gdelt donnees\\gdelt\\*.gkg.csv.zip
  python -m electionxpress ingerer rss donnees\\rss\\*.xml
  python -m electionxpress ingerer declarations donnees\\declarations\\2022.jsonl
  python -m electionxpress ingerer vie-publique donnees\\vp_discours.json --election 2022
  python -m electionxpress classer
  python -m electionxpress meteores --election 2017

Aucune commande ne fait d'appel réseau.
"""

from __future__ import annotations

import argparse
import glob
import json
import sys
from pathlib import Path

from . import classify, config, db, ingest, meteors
from .sources import gdelt, rss, statements
from .windows import compute_windows

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = ROOT / "donnees" / "election_xpress.sqlite"


def _expand(patterns: list[str]) -> list[Path]:
    out = []
    for pat in patterns:
        hits = glob.glob(pat)
        out.extend(Path(h) for h in (hits or [pat]))
    return out


def _current_frozen_sha(cfg_dir: Path) -> str:
    bundle = config.load_bundle(cfg_dir)
    sha = config.bundle_sha256(bundle)
    manifest = cfg_dir / "frozen" / "manifest.json"
    known = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else []
    if not any(e["sha256"] == sha for e in known):
        sys.exit("La configuration actuelle n'est pas figée (ou a changé depuis). Lancez d'abord : python -m electionxpress figer")
    return sha


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="electionxpress")
    ap.add_argument("--base", default=str(DEFAULT_DB), help="fichier SQLite")
    ap.add_argument("--config", default=str(config.DEFAULT_CONFIG_DIR), help="dossier de configuration")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("fenetres", help="affiche les fenêtres F1/F2/F3")
    sub.add_parser("empreinte", help="affiche l'empreinte SHA-256 de la configuration actuelle")
    f = sub.add_parser("figer", help="fige la configuration actuelle")
    f.add_argument("--raison", required=True)
    i = sub.add_parser("ingerer", help="ajoute des documents depuis des fichiers locaux")
    i.add_argument("source", choices=["gdelt", "rss", "declarations", "vie-publique"])
    i.add_argument("fichiers", nargs="+")
    i.add_argument("--election", help="obligatoire pour vie-publique")
    sub.add_parser("classer", help="classement témoin par lexique")
    m = sub.add_parser("meteores", help="détection des idées météores")
    m.add_argument("--election", required=True)
    a = ap.parse_args(argv)

    cfg_dir = Path(a.config)
    bundle = config.load_bundle(cfg_dir)

    if a.cmd == "fenetres":
        for w in compute_windows(bundle["elections"]):
            print(f"{w.election} {w.name} {w.start:%d/%m/%Y} -> {w.end:%d/%m/%Y}")
        return 0
    if a.cmd == "empreinte":
        print(config.bundle_sha256(bundle))
        return 0
    if a.cmd == "figer":
        entry = config.freeze(cfg_dir, reason=a.raison)
        Path(a.base).parent.mkdir(parents=True, exist_ok=True)
        db.register_config(db.connect(a.base), entry)
        print(json.dumps(entry, ensure_ascii=False, indent=2))
        return 0

    Path(a.base).parent.mkdir(parents=True, exist_ok=True)
    conn = db.connect(a.base)
    windows = compute_windows(bundle["elections"])

    if a.cmd == "ingerer":
        files = _expand(a.fichiers)
        if a.source == "gdelt":
            docs = gdelt.read_gkg(files, bundle["sources"])
        elif a.source == "rss":
            docs = rss.read_feed_files(files, bundle["sources"])
        elif a.source == "declarations":
            docs = (d for fp in files for d in statements.read_jsonl(fp))
        else:
            if not a.election:
                sys.exit("--election est obligatoire pour vie-publique")
            docs = (d for fp in files
                    for d in statements.read_vie_publique(fp, bundle["sources"], bundle["lexicons"], a.election))
        print(json.dumps(ingest.ingest(conn, docs, windows), ensure_ascii=False))
        return 0

    sha = _current_frozen_sha(cfg_dir)
    for entry in json.loads((cfg_dir / "frozen" / "manifest.json").read_text(encoding="utf-8")):
        db.register_config(conn, entry)
    if a.cmd == "classer":
        print(json.dumps(classify.classify_all(conn, bundle, sha), ensure_ascii=False))
    elif a.cmd == "meteores":
        print(json.dumps(meteors.detect(conn, bundle, sha, a.election), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
