"""Lecture de fichiers de flux RSS 2.0 ou Atom enregistrés sur le disque.

On ne garde que titre, résumé (tronqué), date et lien : jamais le texte complet des articles.
"""

from __future__ import annotations

import datetime as _dt
import email.utils
import hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Iterable, Iterator
from urllib.parse import urlparse

from .base import Document, as_utc, clean_html

SOURCE_ID = "rss"
_ATOM = "{http://www.w3.org/2005/Atom}"


def _parse_date(s: str | None) -> _dt.datetime | None:
    if not s:
        return None
    s = s.strip()
    try:
        return as_utc(email.utils.parsedate_to_datetime(s))
    except (TypeError, ValueError):
        pass
    try:
        return as_utc(_dt.datetime.fromisoformat(s.replace("Z", "+00:00")))
    except ValueError:
        return None


def _outlet(link: str, fallback: str) -> str:
    host = (urlparse(link).hostname or "").lower()
    return (host[4:] if host.startswith("www.") else host) or fallback


def parse_feed(data: bytes | str) -> tuple[str, list[dict]]:
    """Lit un flux RSS 2.0 ou Atom ; renvoie (titre du flux, éléments bruts : title, summary, link, date, guid)."""
    root = ET.fromstring(data)
    items = []
    if root.tag == f"{_ATOM}feed":
        for e in root.iter(f"{_ATOM}entry"):
            link_el = e.find(f"{_ATOM}link")
            items.append({
                "title": e.findtext(f"{_ATOM}title"),
                "summary": e.findtext(f"{_ATOM}summary") or e.findtext(f"{_ATOM}content"),
                "link": link_el.get("href") if link_el is not None else "",
                "date": e.findtext(f"{_ATOM}published") or e.findtext(f"{_ATOM}updated"),
                "guid": e.findtext(f"{_ATOM}id"),
            })
        return root.findtext(f"{_ATOM}title") or "", items
    channel = root.find("channel")
    channel_title = channel.findtext("title") if channel is not None else ""
    for it in root.iter("item"):
        items.append({
            "title": it.findtext("title"),
            "summary": it.findtext("description"),
            "link": it.findtext("link") or "",
            "date": it.findtext("pubDate") or it.findtext("{http://purl.org/dc/elements/1.1/}date"),
            "guid": it.findtext("guid"),
        })
    return channel_title or "", items


def read_feed_files(paths: Iterable[Path | str], sources_cfg: dict) -> Iterator[Document]:
    max_chars = sources_cfg["rss"].get("summary_max_chars", 600)
    for p in paths:
        channel_title, items = parse_feed(Path(p).read_bytes())
        for it in items:
            when = _parse_date(it["date"])
            if when is None:
                continue
            link = (it["link"] or "").strip()
            title = clean_html(it["title"])
            summary = clean_html(it["summary"])[:max_chars]
            ext = (it["guid"] or link or hashlib.sha256((title + when.isoformat()).encode()).hexdigest()).strip()
            yield Document(
                source_id=SOURCE_ID,
                external_id=ext,
                published_at=when,
                actor_group="presse",
                text_kind="title_summary" if summary else "title",
                title=title,
                body=summary or None,
                url=link or None,
                outlet=_outlet(link, channel_title),
            )


def read_collected(paths: Iterable[Path | str], sources_cfg: dict) -> Iterator[Document]:
    """Lit les fichiers JSONL écrits par la collecte RSS (un élément par ligne, déjà nettoyé).

    Date de l'article : celle du flux ; à défaut (certains flux n'en donnent pas), l'heure à laquelle
    la collecte l'a vu pour la première fois, signalée dans l'annotation « date_source ».
    """
    import json

    for p in paths:
        with open(p, encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                r = json.loads(line)
                when = _parse_date(r.get("date"))
                date_source = "flux"
                if when is None:
                    when = _parse_date(r["vu_le"])
                    date_source = "premiere_collecte"
                link = r.get("lien") or ""
                yield Document(
                    source_id=SOURCE_ID,
                    external_id=r.get("guid") or link,
                    published_at=when,
                    actor_group="presse",
                    text_kind="title_summary" if r.get("resume") else "title",
                    title=r.get("titre") or "",
                    body=r.get("resume") or None,
                    url=link or None,
                    outlet=r.get("media") or _outlet(link, ""),
                    annotations={"flux": r.get("flux", ""), "type_flux": r.get("type", ""), "date_source": date_source},
                )
