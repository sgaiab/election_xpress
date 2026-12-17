"""Normalisation, masquage des noms (candidats, partis) et découpage en mots."""

from __future__ import annotations

import functools
import re
import unicodedata

TOKEN_CANDIDAT = "[CANDIDAT]"
TOKEN_PARTI = "[PARTI]"
TOKEN_CAMPAGNE = "[CAMPAGNE]"
TOKEN_PERSONNALITE = "[PERSONNALITE]"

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
        def pick(key: str) -> list[str]:
            table = masking.get(key, {})
            return table.get(election, []) if election else [c for lst in table.values() for c in lst]

        def names_of(entries: list[str]) -> list[str]:
            out = []
            for c in entries:
                parts = c.split("|")
                first, last = (parts[0], parts[1]) if len(parts) > 1 else ("", parts[0])
                if first:
                    out.append(f"{first} {last}")
                if not (len(parts) > 2 and parts[2] == "complet"):
                    out.append(last)
            return out

        cand = set(names_of(pick("candidates")))
        other = set(names_of(pick("other_figures"))) - cand
        # Les noms longs d'abord, pour masquer « Marine Le Pen » avant « Le Pen ».
        tagged = [(n, TOKEN_CANDIDAT) for n in cand] + [(n, TOKEN_PERSONNALITE) for n in other]
        for n, tok in sorted(tagged, key=lambda nt: len(nt[0]), reverse=True):
            self._patterns.append((_name_pattern(fold(n), False), tok))
        parties = sorted(set(masking.get("parties", [])), key=len, reverse=True)
        for p in parties:
            acronym = p.isupper() and len(p) <= 5
            self._patterns.append((_name_pattern(p if acronym else fold(p), acronym), TOKEN_PARTI))
        for h in masking.get("campaign_hashtags", []):
            self._patterns.append((re.compile(re.escape(fold(h)), re.IGNORECASE), TOKEN_CAMPAGNE))

    def mask(self, text: str) -> str:
        # Les sigles se repèrent sur le texte d'origine (majuscules), les noms sur le texte replié.
        # Texte sans aucune majuscule (titre tiré d'une adresse) : sigles cherchés en minuscules aussi.
        lowercase_only = not any(ch.isupper() for ch in text)
        for pat, tok in self._patterns:
            if pat.flags & re.IGNORECASE:
                continue
            if lowercase_only:
                pat = re.compile(pat.pattern, re.IGNORECASE)
            text = pat.sub(tok, text)
        text = fold(text)
        for tok in (TOKEN_CANDIDAT, TOKEN_PARTI, TOKEN_PERSONNALITE):
            text = text.replace(fold(tok), tok)
        for pat, tok in self._patterns:
            if pat.flags & re.IGNORECASE:
                text = pat.sub(tok, text)
        return text


def tokens(folded_text: str) -> list[str]:
    return _WORD.findall(folded_text)


_RUN = re.compile(r"[\w-]+")
_SIMPLE = re.compile(r"^[\w-]+$")


@functools.lru_cache(maxsize=None)
def _term_matcher(term: str) -> tuple[bool, str | re.Pattern]:
    f = fold(term)
    if _SIMPLE.match(f):
        return True, f
    return False, re.compile(rf"(?<![\w-]){re.escape(f)}(?![\w-])")


@functools.lru_cache(maxsize=4)
def _runs(folded_text: str) -> frozenset[str]:
    return frozenset(_RUN.findall(folded_text))


def contains_term(folded_text: str, term: str) -> bool:
    """Le terme apparaît comme mot entier : ni lettre, ni chiffre, ni trait d'union juste avant ou après.

    Un terme d'un seul bloc (lettres, chiffres, traits d'union) est trouvé si et seulement s'il est
    égal à l'un des blocs maximaux du texte : on teste donc l'appartenance à l'ensemble des blocs,
    gardé en cache pour le texte courant, ce qui donne le même résultat que l'expression régulière,
    en bien plus rapide. Les autres termes (espaces, apostrophes) passent par l'expression régulière.
    """
    simple, m = _term_matcher(term)
    if simple:
        return m in _runs(folded_text)
    return m.search(folded_text) is not None
