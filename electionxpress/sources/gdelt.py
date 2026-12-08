"""Lecture des fichiers GDELT GKG 2.1 (*.gkg.csv ou *.gkg.csv.zip, flux anglais et flux traduit).

Le GKG ne contient pas le texte des articles : on garde l'adresse, le média, la date, le titre
(champ <PAGE_TITLE> des extras) et les annotations GDELT (thèmes, ton, personnes, organisations).
"""

from __future__ import annotations

import csv
import datetime as _dt
import io
import re
import sys
import zipfile
from pathlib import Path
from typing import Iterable, Iterator
from urllib.parse import urlparse

from .base import Document, as_utc, clean_html

SOURCE_ID = "gdelt"

# Colonnes du GKG 2.1 (codebook GDELT).
COL = {
    "id": 0, "date": 1, "collection": 2, "source_name": 3, "url": 4,
    "v2themes": 8, "v2persons": 12, "v2orgs": 14, "tone": 15,
    "translation": 25, "extras": 26,
}
N_COLS = 27

_TITLE = re.compile(r"<PAGE_TITLE>(.*?)</PAGE_TITLE>", re.S)

csv.field_size_limit(min(sys.maxsize, 2**31 - 1))


def _open_lines(path: Path) -> Iterator[str]:
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as z:
            for name in z.namelist():
                with z.open(name) as raw:
                    yield from io.TextIOWrapper(raw, encoding="utf-8", errors="replace")
    else:
        with path.open(encoding="utf-8", errors="replace") as f:
            yield from f


def _domain(url: str, source_name: str) -> str:
    host = (urlparse(url).hostname or source_name or "").lower()
    return host[4:] if host.startswith("www.") else host


def _domain_allowed(domain: str, allowed: set[str]) -> bool:
    return any(domain == d or domain.endswith("." + d) for d in allowed)


def _strip_offsets(field: str) -> str:
    """V2Themes / V2Persons : « valeur,offset;valeur,offset » → valeurs uniques, ordre conservé."""
    seen = []
    for item in field.split(";"):
        v = item.rsplit(",", 1)[0].strip()
        if v and v not in seen:
            seen.append(v)
    return ";".join(seen)


def read_gkg(paths: Iterable[Path | str], sources_cfg: dict) -> Iterator[Document]:
    cfg = sources_cfg["gdelt"]
    allowed = set(cfg["french_domains"])
    lang = cfg.get("accept_translated_lang", "fra")
    for p in paths:
        reader = csv.reader(_open_lines(Path(p)), delimiter="\t", quoting=csv.QUOTE_NONE)
        for row in reader:
            if len(row) < N_COLS:
                continue
            url = row[COL["url"]]
            domain = _domain(url, row[COL["source_name"]])
            translated_fr = f"srclc:{lang}" in row[COL["translation"]]
            if not (_domain_allowed(domain, allowed) or translated_fr):
                continue
            try:
                when = as_utc(_dt.datetime.strptime(row[COL["date"]], "%Y%m%d%H%M%S"))
            except ValueError:
                continue
            m = _TITLE.search(row[COL["extras"]])
            title = clean_html(m.group(1)) if m else None
            tone = row[COL["tone"]].split(",")
            yield Document(
                source_id=SOURCE_ID,
                external_id=row[COL["id"]],
                published_at=when,
                actor_group="presse",
                text_kind="title" if title else "none",
                title=title,
                url=url,
                outlet=domain,
                lang="fr" if (translated_fr or _domain_allowed(domain, allowed)) else None,
                annotations={
                    "gdelt_themes": _strip_offsets(row[COL["v2themes"]]),
                    "gdelt_persons": _strip_offsets(row[COL["v2persons"]]),
                    "gdelt_orgs": _strip_offsets(row[COL["v2orgs"]]),
                    "gdelt_tone": tone[0] if tone and tone[0] else "",
                    "gdelt_polarity": tone[3] if len(tone) > 3 else "",
                },
            )
