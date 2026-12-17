"""Collecte des données de contexte : statistiques publiques officielles (INSEE, ministère de l'Intérieur…).

Ces données ne parlent pas de la campagne : elles décrivent la réalité dans laquelle elle se déroule
(prix, opinion des ménages, chômage, dette, délinquance enregistrée). Elles servent à une question
descriptive : les thèmes de campagne suivent-ils ces évolutions ? Le rapprochement est défini avant
le gel du protocole, jamais après coup.

Chaque source est un fichier téléchargé tel quel (config/sources.json, section « contexte »), rangé
sous donnees/contexte/AAAA-MM-JJ/ avec un manifeste (adresse, taille, empreinte SHA-256, date).
Sources gratuites et publiques, sans clé ni compte.

    py -3 -m electionxpress.collecte_contexte            (toutes les sources)
    py -3 -m electionxpress.collecte_contexte --nom insee_chomage,insee_brent
"""
from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import json
import time
import urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
UA = "election_xpress-recherche/0.1 (projet de recherche ouvert)"


def _get(url: str, timeout: int = 600) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def collect(sources: list[dict], out_root: Path, get=_get, today: str | None = None, log=print) -> list[dict]:
    day = today or _dt.date.today().isoformat()
    out = out_root / day
    out.mkdir(parents=True, exist_ok=True)
    manifest = []
    for s in sources:
        rec = {"nom": s["nom"], "url": s["url"], "recupere_le": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")}
        try:
            data = get(s["url"])
            name = f"{s['nom']}.{s['format']}"
            (out / name).write_bytes(data)
            rec.update(statut="ok", fichier=name, octets=len(data), sha256=hashlib.sha256(data).hexdigest())
        except Exception as e:  # une source en échec n'arrête pas les autres
            rec.update(statut="echec", erreur=f"{type(e).__name__}: {e}"[:300])
        manifest.append(rec)
        log(json.dumps({k: rec[k] for k in ("nom", "statut") if k in rec} | {"octets": rec.get("octets")}, ensure_ascii=False))
        time.sleep(0.5)
    with (out / "manifeste.jsonl").open("a", encoding="utf-8") as f:
        for rec in manifest:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return manifest


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--nom", help="sources à collecter, séparées par des virgules (noms de la configuration)")
    ap.add_argument("--sortie", default=str(RACINE / "donnees" / "contexte"))
    a = ap.parse_args(argv)
    cfg = json.loads((RACINE / "config" / "sources.json").read_text(encoding="utf-8"))["contexte"]["sources"]
    if a.nom:
        cfg = [s for s in cfg if s["nom"] in a.nom.split(",")]
    m = collect(cfg, Path(a.sortie))
    print(f"{sum(r['statut'] == 'ok' for r in m)} sources sur {len(m)}")


if __name__ == "__main__":
    main()
