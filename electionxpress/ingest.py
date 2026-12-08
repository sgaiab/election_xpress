"""Écriture des documents d'une source dans la base, avec rattachement à l'élection et à la fenêtre."""

from __future__ import annotations

import sqlite3
from typing import Iterable

from . import db
from .sources.base import Document
from .windows import Window, assign_window


def ingest(conn: sqlite3.Connection, docs: Iterable[Document], windows: list[Window]) -> dict:
    stats = {"lus": 0, "ajoutes": 0, "doublons": 0, "hors_fenetre": 0}
    now = db.now_utc()
    for d in docs:
        stats["lus"] += 1
        w = assign_window(d.published_at.date(), windows)
        if w is None:
            stats["hors_fenetre"] += 1
        cur = conn.execute(
            """INSERT OR IGNORE INTO documents
               (source_id, external_id, url, outlet, actor_group, published_at, election, window_name,
                lang, title, body, text_kind, content_sha256, ingested_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                d.source_id, d.external_id, d.url, d.outlet, d.actor_group, d.published_at.isoformat(),
                w.election if w else None, w.name if w else None, d.lang, d.title, d.body, d.text_kind,
                db.content_hash(d.title, d.body), now,
            ),
        )
        if cur.rowcount == 0:
            stats["doublons"] += 1
            continue
        stats["ajoutes"] += 1
        doc_id = cur.lastrowid
        conn.executemany(
            "INSERT OR REPLACE INTO source_annotations (doc_id, key, value) VALUES (?, ?, ?)",
            [(doc_id, k, v) for k, v in d.annotations.items() if v],
        )
    conn.commit()
    return stats
