"""Idées météores (cadrage §6 quater) : expressions qui flambent brièvement puis disparaissent.

Unité : expression de 2 à 4 mots, après masquage des noms de candidats et de partis. Les
expressions qui contiennent un jeton [CANDIDAT] ou [PARTI] sont écartées : on suit des idées,
pas des personnes.

Règle (paramètres dans config/meteors.json, figés avant de regarder les résultats) :
- part quotidienne = documents du jour contenant l'expression / documents du jour ;
- référence = médiane de cette part sur toute la période de l'élection (F1 à F3), avec un plancher ;
- jours de pic = part >= peak_ratio × référence ; le pic (du premier au dernier jour de pic) dure
  au plus max_peak_days jours ;
- après le pic, la part reste <= fall_ratio × référence jusqu'à la fin, sur au moins max_peak_days jours.

Contrôle au hasard : on mélange l'ordre des jours de chaque série et on recompte les météores.
Le nombre observé n'est retenu comme signal que s'il dépasse nettement ce que donne le hasard.

Traçage de la source (second temps) : pour chaque météore, première date d'apparition par
groupe d'acteurs (candidats en bloc, presse, plus tard public). Jamais candidat par candidat.
"""

from __future__ import annotations

import datetime as _dt
import random
import sqlite3
import statistics
from collections import defaultdict

from . import db
from .text import TOKEN_CAMPAGNE, TOKEN_CANDIDAT, TOKEN_PARTI, TOKEN_PERSONNALITE, Masker, tokens
from .windows import compute_windows

_MASK_TOKENS = {TOKEN_CANDIDAT.lower(), TOKEN_PARTI.lower(), TOKEN_CAMPAGNE.lower(), TOKEN_PERSONNALITE.lower(),
                TOKEN_CANDIDAT, TOKEN_PARTI, TOKEN_CAMPAGNE, TOKEN_PERSONNALITE}


def ngrams(words: list[str], nmin: int, nmax: int, stop: set[str]) -> set[str]:
    out = set()
    for n in range(nmin, nmax + 1):
        for i in range(len(words) - n + 1):
            g = words[i:i + n]
            if g[0] in stop or g[-1] in stop:
                continue
            if any(w in _MASK_TOKENS for w in g):
                continue
            if all(w.isdigit() for w in g):
                continue
            out.add(" ".join(g))
    return out


def is_meteor(series: list[float], p: dict) -> tuple[bool, int, int, float]:
    """Renvoie (météore ?, indice début pic, indice fin pic, référence)."""
    ref = max(statistics.median(series), p["median_floor"])
    peak = [i for i, s in enumerate(series) if s >= p["peak_ratio"] * ref]
    if not peak:
        return False, -1, -1, ref
    start, end = peak[0], peak[-1]
    if end - start + 1 > p["max_peak_days"]:
        return False, start, end, ref
    after = series[end + 1:]
    if len(after) < p["max_peak_days"]:
        return False, start, end, ref
    if any(s > p["fall_ratio"] * ref for s in after):
        return False, start, end, ref
    return True, start, end, ref


def detect(conn: sqlite3.Connection, bundle: dict, config_sha: str, election: str) -> dict:
    db.require_config(conn, config_sha)
    p = bundle["meteors"]
    lex = bundle["lexicons"]
    stop = set(lex["stopwords"])
    wins = [w for w in compute_windows(bundle["elections"]) if w.election == election]
    if not wins:
        raise KeyError(f"élection inconnue : {election}")
    first_day, last_day = min(w.start for w in wins), max(w.end for w in wins)
    days = [first_day + _dt.timedelta(days=i) for i in range((last_day - first_day).days + 1)]
    index = {d: i for i, d in enumerate(days)}

    masker = Masker(lex, election)
    day_totals = [0] * len(days)
    counts: dict[str, list[int]] = defaultdict(lambda: [0] * len(days))
    first_seen: dict[str, dict[str, str]] = defaultdict(dict)
    rows = conn.execute(
        """SELECT published_at, actor_group, title, body FROM documents
           WHERE election = ? AND text_kind != 'none' ORDER BY published_at""",
        (election,),
    ).fetchall()
    for r in rows:
        when = _dt.datetime.fromisoformat(r["published_at"])
        i = index.get(when.date())
        if i is None:
            continue
        day_totals[i] += 1
        text = masker.mask(" ".join(x for x in (r["title"], r["body"]) if x))
        for g in ngrams(tokens(text), p["ngram_min"], p["ngram_max"], stop):
            counts[g][i] += 1
            first_seen[g].setdefault(r["actor_group"], r["published_at"])

    def share(c: list[int]) -> list[float]:
        return [c[i] / day_totals[i] if day_totals[i] else 0.0 for i in range(len(days))]

    eligible = {g: share(c) for g, c in counts.items() if sum(c) >= p["min_total_docs"]}
    found = []
    for g, s in eligible.items():
        ok, a, b, ref = is_meteor(s, p)
        if ok:
            found.append({
                "unit": g, "peak_start": days[a].isoformat(), "peak_end": days[b].isoformat(),
                "peak_share": max(s[a:b + 1]), "median_share": ref, "first_seen": first_seen[g],
            })

    rng = random.Random(p["placebo_seed"])
    placebo_counts = []
    for _ in range(p["placebo_runs"]):
        n = 0
        for s in eligible.values():
            shuffled = s[:]
            rng.shuffle(shuffled)
            n += is_meteor(shuffled, p)[0]
        placebo_counts.append(n)
    observed = len(found)
    p_value = (1 + sum(1 for n in placebo_counts if n >= observed)) / (1 + len(placebo_counts))
    by_group_first = defaultdict(int)
    for m in found:
        if m["first_seen"]:
            by_group_first[min(m["first_seen"], key=m["first_seen"].get)] += 1

    summary = {
        "election": election,
        "documents": len(rows),
        "expressions_eligibles": len(eligible),
        "meteores": observed,
        "placebo_moyenne": statistics.mean(placebo_counts) if placebo_counts else None,
        "placebo_p": p_value,
        "signal": p_value <= p["placebo_alpha"],
        "premier_groupe": dict(by_group_first),
    }
    cur = conn.execute(
        "INSERT INTO runs (kind, config_sha256, election, started_at, params_json, summary_json) VALUES (?, ?, ?, ?, ?, ?)",
        ("meteores", config_sha, election, db.now_utc(), db.json_dumps(p), db.json_dumps(summary)),
    )
    run_id = cur.lastrowid
    conn.executemany(
        """INSERT INTO meteors (run_id, unit, peak_start, peak_end, peak_share, median_share, first_seen_json)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        [(run_id, m["unit"], m["peak_start"], m["peak_end"], m["peak_share"], m["median_share"],
          db.json_dumps(m["first_seen"])) for m in found],
    )
    conn.commit()
    summary["run_id"] = run_id
    return summary
