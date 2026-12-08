"""Base SQLite : documents de toutes les sources, classements versionnés par empreinte de configuration."""

from __future__ import annotations

import datetime as _dt
import hashlib
import json
import sqlite3
from pathlib import Path

SCHEMA_VERSION = 1

SCHEMA = """
CREATE TABLE IF NOT EXISTS meta (
    key   TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

-- Versions de configuration figées connues de la base.
CREATE TABLE IF NOT EXISTS config_versions (
    sha256        TEXT PRIMARY KEY,
    frozen_on     TEXT NOT NULL,
    reason        TEXT NOT NULL DEFAULT '',
    registered_at TEXT NOT NULL
);

-- Une ligne par document, quelle que soit la source (presse, déclarations, plus tard X).
-- text_kind dit ce qui est stocké : 'title', 'title_summary' (presse : jamais le texte complet),
-- 'full_text' (déclarations publiques), 'none' (métadonnées seules).
CREATE TABLE IF NOT EXISTS documents (
    doc_id         INTEGER PRIMARY KEY,
    source_id      TEXT NOT NULL,
    external_id    TEXT NOT NULL,
    url            TEXT,
    outlet         TEXT,
    actor_group    TEXT NOT NULL CHECK (actor_group IN ('presse', 'candidats', 'politiques', 'public', 'medias')),
    published_at   TEXT NOT NULL,          -- ISO 8601, UTC
    election       TEXT,                   -- '2017', '2022', '2027' ou NULL hors fenêtres
    window_name    TEXT,                   -- 'F1', 'F2', 'F3' ou NULL
    lang           TEXT,
    title          TEXT,
    body           TEXT,
    text_kind      TEXT NOT NULL CHECK (text_kind IN ('title', 'title_summary', 'full_text', 'none')),
    content_sha256 TEXT NOT NULL,
    ingested_at    TEXT NOT NULL,
    UNIQUE (source_id, external_id)
);
CREATE INDEX IF NOT EXISTS idx_documents_window ON documents (election, window_name, published_at);
CREATE INDEX IF NOT EXISTS idx_documents_hash ON documents (content_sha256);

-- Annotations fournies par la source elle-même (ex. thèmes et ton GDELT), gardées telles quelles.
CREATE TABLE IF NOT EXISTS source_annotations (
    doc_id INTEGER NOT NULL REFERENCES documents (doc_id) ON DELETE CASCADE,
    key    TEXT NOT NULL,
    value  TEXT NOT NULL,
    PRIMARY KEY (doc_id, key)
);

-- Classements : un même document peut avoir plusieurs classements, un par (version de config, méthode).
CREATE TABLE IF NOT EXISTS classifications (
    doc_id          INTEGER NOT NULL REFERENCES documents (doc_id) ON DELETE CASCADE,
    config_sha256   TEXT NOT NULL REFERENCES config_versions (sha256),
    method          TEXT NOT NULL,          -- 'lexique' (témoin), plus tard 'ia-<modèle>', 'humain'
    corpus_a        INTEGER NOT NULL CHECK (corpus_a IN (0, 1)),
    theme_main      INTEGER NOT NULL CHECK (theme_main BETWEEN 0 AND 15),
    theme_secondary INTEGER CHECK (theme_secondary BETWEEN 1 AND 15),
    emotion         TEXT CHECK (emotion IN ('colere', 'peur', 'moquerie', 'espoir', 'neutre')),
    aggressiveness  INTEGER CHECK (aggressiveness BETWEEN 0 AND 2),
    arg_form        TEXT CHECK (arg_form IN ('P0', 'P1', 'P2', 'I')),
    nuance_per_1000 REAL,
    created_at      TEXT NOT NULL,
    PRIMARY KEY (doc_id, config_sha256, method)
);

-- Traces des analyses (météores, etc.) : paramètres et résultat agrégé.
CREATE TABLE IF NOT EXISTS runs (
    run_id        INTEGER PRIMARY KEY,
    kind          TEXT NOT NULL,
    config_sha256 TEXT NOT NULL REFERENCES config_versions (sha256),
    election      TEXT,
    started_at    TEXT NOT NULL,
    params_json   TEXT NOT NULL,
    summary_json  TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS meteors (
    run_id          INTEGER NOT NULL REFERENCES runs (run_id) ON DELETE CASCADE,
    unit            TEXT NOT NULL,          -- expression masquée (aucun nom de candidat ni de parti)
    peak_start      TEXT NOT NULL,
    peak_end        TEXT NOT NULL,
    peak_share      REAL NOT NULL,
    median_share    REAL NOT NULL,
    first_seen_json TEXT NOT NULL,          -- première date par groupe d'acteurs (traçage de la source)
    PRIMARY KEY (run_id, unit)
);
"""


def now_utc() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat()


def connect(path: Path | str) -> sqlite3.Connection:
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    conn.execute(
        "INSERT OR IGNORE INTO meta (key, value) VALUES ('schema_version', ?)", (str(SCHEMA_VERSION),)
    )
    conn.commit()
    return conn


def register_config(conn: sqlite3.Connection, entry: dict) -> None:
    conn.execute(
        "INSERT OR IGNORE INTO config_versions (sha256, frozen_on, reason, registered_at) VALUES (?, ?, ?, ?)",
        (entry["sha256"], entry["frozen_on"], entry.get("reason", ""), now_utc()),
    )
    conn.commit()


def require_config(conn: sqlite3.Connection, sha: str) -> None:
    row = conn.execute("SELECT 1 FROM config_versions WHERE sha256 = ?", (sha,)).fetchone()
    if row is None:
        raise RuntimeError(
            "configuration non figée : lancez « python -m electionxpress freeze » avant de classer ou d'analyser"
        )


def content_hash(*parts: str | None) -> str:
    h = hashlib.sha256()
    for p in parts:
        h.update((p or "").encode("utf-8"))
        h.update(b"\x1f")
    return h.hexdigest()


def json_dumps(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)
