"""Classement témoin par lexique (cadrage §9) : la base de comparaison que tout classement par IA
devra battre. Écrit un classement par document, rattaché à l'empreinte de la configuration figée.

Ce classement ne remplit que ce qu'un lexique peut honnêtement mesurer : appartenance au corpus A,
thème principal et secondaire, marqueurs de nuance. Émotion, agressivité et forme de l'argument
restent vides (NULL) jusqu'au classement par IA ou humain.
"""

from __future__ import annotations

import re
import sqlite3

from . import db
from .text import TOKEN_CANDIDAT, Masker, contains_term, fold, tokens

METHOD = "lexique"


def is_corpus_a(folded: str, lexicons: dict, source_id: str | None = None) -> bool:
    # Les termes conditionnels (candidat, sondage...) ne comptent qu'avec un terme électoral :
    # ils n'ajoutent donc rien à la règle « au moins un terme électoral ».
    # Presse : un article qui cite un candidat officiel entre aussi (même règle pour tous).
    if source_id in lexicons.get("corpus_a_candidat_cite_sources", []) and TOKEN_CANDIDAT in folded:
        return True
    return any(contains_term(folded, t) for t in lexicons["corpus_a_terms"])


def theme_scores(folded: str, themes_cfg: dict) -> dict[int, int]:
    scores = {}
    for tid, t in themes_cfg["themes"].items():
        n = sum(1 for kw in t["keywords"] if contains_term(folded, kw))
        if n:
            scores[int(tid)] = n
    return scores


def pick_themes(scores: dict[int, int]) -> tuple[int, int | None]:
    """Thème principal = le plus de mots-clés ; égalité départagée par le plus petit numéro (règle fixe)."""
    if not scores:
        return 0, None
    ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    main = ranked[0][0]
    second = ranked[1][0] if len(ranked) > 1 else None
    return main, second


def nuance_per_1000(folded: str, lexicons: dict) -> float | None:
    words = tokens(folded)
    if not words:
        return None
    hits = sum(
        len(re.findall(rf"(?<![\w-]){re.escape(fold(m))}(?![\w-])", folded)) for m in lexicons["nuance_markers"]
    )
    return 1000.0 * hits / len(words)


def classify_all(conn: sqlite3.Connection, bundle: dict, config_sha: str) -> dict:
    db.require_config(conn, config_sha)
    lex, themes = bundle["lexicons"], bundle["themes"]
    maskers: dict[str | None, Masker] = {}
    rows = conn.execute(
        """SELECT d.doc_id, d.source_id, d.election, d.title, d.body FROM documents d
           WHERE d.text_kind != 'none' AND NOT EXISTS (
               SELECT 1 FROM classifications c
               WHERE c.doc_id = d.doc_id AND c.config_sha256 = ? AND c.method = ?)""",
        (config_sha, METHOD),
    ).fetchall()
    now = db.now_utc()
    for r in rows:
        m = maskers.setdefault(r["election"], Masker(lex, r["election"]))
        masked = m.mask(" ".join(p for p in (r["title"], r["body"]) if p))
        main, second = pick_themes(theme_scores(masked, themes))
        conn.execute(
            """INSERT INTO classifications
               (doc_id, config_sha256, method, corpus_a, theme_main, theme_secondary, nuance_per_1000, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (r["doc_id"], config_sha, METHOD, int(is_corpus_a(masked, lex, r["source_id"])), main, second,
             nuance_per_1000(masked, lex), now),
        )
    conn.commit()
    return {"classes": len(rows), "config_sha256": config_sha, "methode": METHOD}
