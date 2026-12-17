"""Lecture des fichiers GDELT GKG 2.1 (*.gkg.csv ou *.gkg.csv.zip, flux anglais et flux traduit).

Le GKG ne contient pas le texte des articles : on garde l'adresse, le média, la date et les
annotations GDELT (thèmes, ton, personnes, organisations).

Texte analysé = les mots du titre repris dans l'adresse de l'article (décision du 09/12/2026).
GDELT ne donne pas les titres en 2017 ; pour que 2017, 2022 et 2027 soient comparables, la même
règle s'applique partout, même quand le vrai titre existe. Le vrai titre (<PAGE_TITLE>), quand il
existe, est gardé à part (annotation « titre_page ») pour mesurer l'écart entre les deux.
Une adresse qui contient moins de mots_min_adresse mots n'est pas analysée (text_kind 'none').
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

_ELIDED = {"l", "d", "j", "n", "s", "c", "m", "t", "qu", "jusqu", "lorsqu", "puisqu"}
_EXT = re.compile(r"\.(s?html?|php|aspx?|jsp|cms)$", re.I)
_WORDISH = re.compile(r"^(?:[a-z]+|\d{1,4})$")
# Restes d'apostrophes ou de guillemets codés dans les adresses (« l-039-aime » -> « l'aime »).
_ENTITIES = {"039", "39", "8217", "rsquo", "lsquo", "quot", "amp", "x27", "laquo", "raquo"}


def url_words(url: str) -> list[str]:
    """Mots du titre dans l'adresse : le segment du chemin qui en contient le plus.

    « /politique/article/2017/01/15/le-pouvoir-d-achat-au-coeur-du-debat_5062.html »
    -> ["le", "pouvoir", "d'achat", "au", "coeur", "du", "debat"]
    Les identifiants (longues suites de chiffres, codes mêlant lettres et chiffres) sont écartés,
    et les élisions recollées (d-achat -> d'achat).
    """
    path = urlparse(url).path.lower()
    best: list[str] = []
    for seg in path.split("/"):
        seg = _EXT.sub("", seg)
        words = [w for w in re.split(r"[-_+]", seg) if w and w not in _ENTITIES and _WORDISH.match(w)]
        letters = [w for w in words if w.isalpha()]
        if len(letters) >= 2 and len(letters) > len([x for x in best if x.isalpha()]):
            best = words
    while best and best[-1].isdigit():
        best = best[:-1]
    out: list[str] = []
    i = 0
    while i < len(best):
        w = best[i]
        if w in _ELIDED and i + 1 < len(best) and best[i + 1].isalpha():
            out.append(f"{w}'{best[i + 1]}")
            i += 2
            continue
        out.append(w)
        i += 1
    return out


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
    min_words = cfg.get("mots_min_adresse", 4)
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
            page_title = clean_html(m.group(1)) if m else ""
            words = url_words(url)
            title = " ".join(words) if len([w for w in words if w.isalpha()]) >= min_words else None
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
                # Flux traduit avec langue source française : article en français. Sinon, flux
                # principal de GDELT, donc article en anglais, même pour un média français.
                lang="fr" if translated_fr else "en",
                annotations={
                    "gdelt_themes": _strip_offsets(row[COL["v2themes"]]),
                    "gdelt_persons": _strip_offsets(row[COL["v2persons"]]),
                    "gdelt_orgs": _strip_offsets(row[COL["v2orgs"]]),
                    "gdelt_tone": tone[0] if tone and tone[0] else "",
                    "gdelt_polarity": tone[3] if len(tone) > 3 else "",
                    "liste_medias": "1" if _domain_allowed(domain, allowed) else "0",
                    "titre_page": page_title,
                },
            )
