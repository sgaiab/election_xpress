from __future__ import annotations

import datetime as _dt
import html
import re
from dataclasses import dataclass, field


@dataclass
class Document:
    source_id: str
    external_id: str
    published_at: _dt.datetime  # aware, UTC
    actor_group: str            # 'presse', 'candidats', 'politiques', 'public', 'medias'
    text_kind: str              # 'title', 'title_summary', 'full_text', 'none'
    title: str | None = None
    body: str | None = None
    url: str | None = None
    outlet: str | None = None
    lang: str | None = "fr"
    annotations: dict[str, str] = field(default_factory=dict)

    @property
    def text(self) -> str:
        return " ".join(p for p in (self.title, self.body) if p)


_TAG = re.compile(r"<[^>]+>")
_SPACE = re.compile(r"\s+")


def clean_html(s: str | None) -> str:
    if not s:
        return ""
    return _SPACE.sub(" ", html.unescape(_TAG.sub(" ", s))).strip()


def as_utc(d: _dt.datetime) -> _dt.datetime:
    if d.tzinfo is None:
        return d.replace(tzinfo=_dt.timezone.utc)
    return d.astimezone(_dt.timezone.utc)
