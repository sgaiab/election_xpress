"""Lecture d'un plan de site (sitemap.xml, protocole sitemaps.org).

Un plan de site est un fichier publié par le site lui-même à l'intention des robots : il liste les
adresses de ses pages, parfois avec leur date de modification (« lastmod »). On s'en sert pour les
sites de candidats et de partis qui n'ont pas de flux RSS ; on ne lit jamais les pages elles-mêmes.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET

_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
_NEWS = "{http://www.google.com/schemas/sitemap-news/0.9}"


def parse_sitemap(data: bytes | str) -> tuple[str, list[dict]]:
    """Renvoie (genre, entrées) ; genre « urlset » (pages) ou « sitemapindex » (liste d'autres plans).

    Chaque entrée : {"loc": adresse, "lastmod": date ou "", "titre": "", "publication": ""}.
    Plans « Google Actualités » (extension news) : « titre » et « publication » viennent de
    <news:title> et <news:publication_date>, renseignés par le média lui-même.
    """
    root = ET.fromstring(data)
    tag = root.tag.replace(_NS, "")
    if tag not in ("urlset", "sitemapindex"):
        raise ValueError(f"pas un plan de site : <{tag}>")
    child = "url" if tag == "urlset" else "sitemap"
    out = []
    for e in root.iter(f"{_NS}{child}"):
        loc = (e.findtext(f"{_NS}loc") or "").strip()
        if loc:
            out.append({"loc": loc, "lastmod": (e.findtext(f"{_NS}lastmod") or "").strip(),
                        "titre": (e.findtext(f"{_NEWS}news/{_NEWS}title") or "").strip(),
                        "publication": (e.findtext(f"{_NEWS}news/{_NEWS}publication_date") or "").strip()})
    return tag, out
