"""Déclarations publiques des candidats : débats télévisés, programmes, discours.

Deux entrées :
- read_jsonl : fichier JSONL tenu à la main (une ligne par texte : débat, programme, profession de foi).
  Champs : id, date (AAAA-MM-JJ ou ISO), title, url, et soit text, soit text_file (chemin relatif au JSONL).
- read_vie_publique : fichier de métadonnées DILA (vp_discours.json). Ne garde que les discours dont
  un intervenant figure dans la liste des candidats de l'élection concernée, avec la même règle
  pour tous. Les noms de champs viennent de config/sources.json et sont À VÉRIFIER sur le vrai fichier.

Tous les candidats sont rangés dans un seul groupe d'acteurs, « candidats ».
"""

from __future__ import annotations

import datetime as _dt
import json
import unicodedata
from pathlib import Path
from typing import Iterator

from .base import Document, as_utc

SOURCE_JSONL = "declarations"
SOURCE_VP = "vie-publique"


def _parse_date(s: str) -> _dt.datetime:
    s = s.strip()
    if len(s) == 10:
        return as_utc(_dt.datetime.fromisoformat(s + "T12:00:00"))
    return as_utc(_dt.datetime.fromisoformat(s.replace("Z", "+00:00")))


def read_jsonl(path: Path | str) -> Iterator[Document]:
    path = Path(path)
    with path.open(encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            rec = json.loads(line)
            text = rec.get("text")
            if text is None and rec.get("text_file"):
                text = (path.parent / rec["text_file"]).read_text(encoding="utf-8")
            if not rec.get("id") or not rec.get("date"):
                raise ValueError(f"{path}:{n} : champs id et date obligatoires")
            yield Document(
                source_id=SOURCE_JSONL,
                external_id=str(rec["id"]),
                published_at=_parse_date(rec["date"]),
                actor_group="candidats",
                text_kind="full_text" if text else "none",
                title=rec.get("title"),
                body=text,
                url=rec.get("url"),
                outlet=rec.get("outlet"),
            )


def _fold(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def read_vie_publique(path: Path | str, sources_cfg: dict, lexicons: dict, election: str) -> Iterator[Document]:
    fields = sources_cfg["statements"]["vie_publique_fields"]
    # Nom seul, ou « Prénom Nom » quand le nom seul est un mot courant (format « Prénom|Nom|complet »).
    surnames = [_fold(f"{p[0]} {p[1]}" if p[2:] == ["complet"] else p[1])
                for p in (c.split("|") for c in lexicons["masking"]["candidates"].get(election, []))]
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    records = data if isinstance(data, list) else next(v for v in data.values() if isinstance(v, list))
    for rec in records:
        speakers = rec.get(fields["speakers"]) or ""
        if isinstance(speakers, list):
            speakers = " ; ".join(json.dumps(s, ensure_ascii=False) if not isinstance(s, str) else s for s in speakers)
        folded = _fold(str(speakers))
        if not any(sn in folded for sn in surnames):
            continue
        date = rec.get(fields["date"])
        if not date:
            continue
        yield Document(
            source_id=SOURCE_VP,
            external_id=str(rec.get(fields["id"])),
            published_at=_parse_date(str(date)[:10]),
            actor_group="candidats",
            text_kind="title",
            title=rec.get(fields["title"]),
            url=rec.get(fields["url"]),
            outlet="vie-publique.fr",
        )
