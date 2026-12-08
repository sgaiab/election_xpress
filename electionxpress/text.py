"""Normalisation, masquage des noms (candidats, partis) et découpage en mots."""

from __future__ import annotations

import re
import unicodedata

TOKEN_CANDIDAT = "[CANDIDAT]"
TOKEN_PARTI = "[PARTI]"
TOKEN_CAMPAGNE = "[CAMPAGNE]"

_WORD = re.compile(r"\[[A-Z]+\]|[a-z0-9]+(?:[-'][a-z0-9]+)*|\d+\.\d+")


def fold(s: str) -> str:
    """Minuscules, accents retirés, apostrophes typographiques unifiées."""
    s = s.replace("’", "'").replace("‘", "'")
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c)).lower()


def _name_pattern(name: str, case_sensitive: bool) -> re.Pattern:
    body = re.escape(name).replace(r"\ ", r"\s+").replace(r"\-", r"[-\s]")
    flags = 0 if case_sensitive else re.IGNORECASE
    return re.compile(rf"(?<![\w-]){body}(?![\w-])", flags)


class Masker:
    """Remplace, avec la même règle pour tous, les noms de candidats et de partis par des jetons neutres."""

    def __init__(self, lexicons: dict, election: str | None):
        masking = lexicons["masking"]
        self._patterns: list[tuple[re.Pattern, str]] = []
        candidates = masking["candidates"].get(election, []) if election else [
            c for lst in masking["candidates"].values() for c in lst
        ]
        names = []
        for c in candidates:
            first, _, last = c.rpartition("|")
            if first:
                names.append(f"{first} {last}")
            names.append(last)
        # Les noms longs d'abord, pour masquer « Marine Le Pen » avant « Le Pen ».
        for n in sorted(set(names), key=len, reverse=True):
            self._patterns.append((_name_pattern(fold(n), False), TOKEN_CANDIDAT))
        parties = sorted(set(masking.get("parties", [])), key=len, reverse=True)
        for p in parties:
            acronym = p.isupper() and len(p) <= 5
            self._patterns.append((_name_pattern(p if acronym else fold(p), acronym), TOKEN_PARTI))
        for h in masking.get("campaign_hashtags", []):
            self._patterns.append((re.compile(re.escape(fold(h)), re.IGNORECASE), TOKEN_CAMPAGNE))

    def mask(self, text: str) -> str:
        # Les sigles se repèrent sur le texte d'origine (majuscules), les noms sur le texte replié.
        for pat, tok in self._patterns:
            if pat.flags & re.IGNORECASE:
                continue
            text = pat.sub(tok, text)
        text = fold(text).replace(fold(TOKEN_CANDIDAT), TOKEN_CANDIDAT).replace(fold(TOKEN_PARTI), TOKEN_PARTI)
        for pat, tok in self._patterns:
            if pat.flags & re.IGNORECASE:
                text = pat.sub(tok, text)
        return text


def tokens(folded_text: str) -> list[str]:
    return _WORD.findall(folded_text)


def contains_term(folded_text: str, term: str) -> bool:
    return re.search(rf"(?<![\w-]){re.escape(fold(term))}(?![\w-])", folded_text) is not None
