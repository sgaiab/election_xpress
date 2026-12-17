"""Outils communs aux tests : configuration copiée dans un dossier temporaire, lignes GKG fictives."""

from __future__ import annotations

import shutil
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
CONFIG = ROOT / "config"


def temp_config() -> Path:
    d = Path(tempfile.mkdtemp(prefix="electionxpress_cfg_"))
    for p in CONFIG.glob("*.json"):
        shutil.copy(p, d / p.name)
    return d


def gkg_row(rec_id: str, date: str, url: str, title: str = "", translation: str = "",
            themes: str = "", persons: str = "", tone: str = "-2.5,1.0,3.5,4.5,20,0,300",
            gcam: str = "") -> str:
    cols = [""] * 27
    cols[0] = rec_id
    cols[1] = date
    cols[2] = "1"
    cols[3] = url.split("/")[2] if "//" in url else ""
    cols[4] = url
    cols[8] = themes
    cols[12] = persons
    cols[15] = tone
    cols[17] = gcam
    cols[25] = translation
    cols[26] = f"<PAGE_TITLE>{title}</PAGE_TITLE>" if title else ""
    return "\t".join(cols)


def write_gkg(path: Path, rows: list[str], zipped: bool = False) -> Path:
    text = "\n".join(rows) + "\n"
    if zipped:
        with zipfile.ZipFile(path, "w") as z:
            z.writestr(path.stem, text)
    else:
        path.write_text(text, encoding="utf-8")
    return path
