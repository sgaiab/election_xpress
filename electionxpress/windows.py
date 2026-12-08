"""Fenêtres d'analyse F1, F2, F3 calculées depuis les dates des tours (cadrage §1)."""

from __future__ import annotations

import datetime as _dt
from dataclasses import dataclass


@dataclass(frozen=True)
class Window:
    election: str
    name: str
    start: _dt.date
    end: _dt.date  # inclus

    def contains(self, day: _dt.date) -> bool:
        return self.start <= day <= self.end


def compute_windows(elections_cfg: dict) -> list[Window]:
    out = []
    for year, e in sorted(elections_cfg["elections"].items()):
        r1 = _dt.date.fromisoformat(e["round1"])
        r2 = _dt.date.fromisoformat(e["round2"])
        d = _dt.timedelta
        out.append(Window(year, "F1", r1 - d(days=105), r1 - d(days=46)))
        out.append(Window(year, "F2", r1 - d(days=45), r1 - d(days=1)))
        out.append(Window(year, "F3", r1, r2 - d(days=1)))
    return out


def assign_window(day: _dt.date, windows: list[Window]) -> Window | None:
    for w in windows:
        if w.contains(day):
            return w
    return None
