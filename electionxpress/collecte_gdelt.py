"""Collecte GDELT : seule commande du projet qui accède au réseau.

Télécharge les fichiers GKG 2.1 du flux traduit (un fichier par quart d'heure), garde les seules
lignes dont la langue source est le français, et écrit un extrait par jour. Le fichier brut est
supprimé après lecture, sauf avec --garder-bruts : il reste disponible à son adresse publique
chez GDELT, et son empreinte SHA-256 et sa taille sont consignées dans le manifeste, ce qui
permet à quiconque de le retélécharger et de vérifier qu'il n'a pas changé.

Pourquoi le seul flux traduit : le flux principal de GDELT ne contient que des articles en
anglais ; tous les articles en français passent par le flux traduit.

Exemples (depuis le dossier election_xpress) :
  py -3 -m electionxpress.collecte_gdelt --election 2017 --fenetre F1 --estimer
  py -3 -m electionxpress.collecte_gdelt --election 2017 --fenetre F1 --max-fichiers 4
  py -3 -m electionxpress.collecte_gdelt --election 2017 --fenetre F1

Comptages de mots (GCAM) : la colonne GCAM de GDELT compte, sur le texte entier de l'article, les
mots de milliers de catégories de dictionnaires. Elle est trop lourde pour être gardée entière :
seules les entrées listées dans config/sources.json (gdelt.gcam_garder) sont écrites, dans un
fichier à part par jour (AAAAMMJJ.fr.gcam.csv : identifiant, date, entrées gardées).
Avec --gcam-seul, on repasse sur des fichiers déjà collectés pour n'écrire que ce fichier ; le
manifeste à part (manifeste_gcam.jsonl) note si chaque fichier est identique, octet pour octet,
à celui de la première collecte.
  py -3 -m electionxpress.collecte_gdelt --election 2017 --fenetre F1 --gcam-seul

La collecte reprend là où elle s'est arrêtée : un quart d'heure déjà présent dans le manifeste
n'est pas retéléchargé. Gratuit : aucune clé, aucun compte.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import io
import json
import random
import sys
import time
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

from . import config
from .windows import compute_windows

BASE_URL = "https://data.gdeltproject.org/gdeltv2/{ts}.translation.gkg.csv.zip"
USER_AGENT = "election_xpress-recherche/0.1"
ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = ROOT / "donnees" / "gdelt"

# Colonnes gardées dans l'extrait (les autres, très lourdes et inutiles ici, sont vidées).
KEEP_COLS = {0, 1, 2, 3, 4, 7, 8, 11, 12, 13, 14, 15, 16, 22, 23, 25, 26}
N_COLS = 27
LANG_MARK = "srclc:fra"
GCAM_COL = 17


def gcam_filter(field: str, keep: list[str]) -> str:
    """Garde les entrées « clé:valeur » dont la clé est dans keep, ou commence par « entrée. »."""
    exact = set(keep)
    prefixes = tuple(k + "." for k in keep)
    out = []
    for kv in field.split(","):
        key = kv.split(":", 1)[0]
        if ":" in kv and (key in exact or key.startswith(prefixes)):
            out.append(kv)
    return ",".join(out)


def timestamps(start: _dt.date, end: _dt.date) -> list[str]:
    out = []
    t = _dt.datetime.combine(start, _dt.time(0, 0))
    stop = _dt.datetime.combine(end, _dt.time(23, 45))
    while t <= stop:
        out.append(t.strftime("%Y%m%d%H%M%S"))
        t += _dt.timedelta(minutes=15)
    return out


def _request(url: str, method: str = "GET", tries: int = 4) -> tuple[int, bytes, int]:
    """Renvoie (statut HTTP, contenu, taille annoncée). 404 n'est pas une erreur : GDELT a des trous."""
    last = None
    for k in range(tries):
        try:
            req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=120) as r:
                size = int(r.headers.get("Content-Length") or 0)
                return r.status, (r.read() if method == "GET" else b""), size
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, b"", 0
            last = e
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last = e
        time.sleep(2 ** k * 5)
    raise RuntimeError(f"échec après {tries} essais : {url} ({last})")


def filter_french(raw_zip: bytes, gcam_keep: list[str] | None = None) -> tuple[int, list[str], list[str]]:
    """Lit un fichier GKG zippé ; renvoie (nombre total de lignes, lignes françaises allégées,
    lignes GCAM « identifiant, date, entrées gardées », vide si gcam_keep n'est pas donné)."""
    total, kept, gcam = 0, [], []
    with zipfile.ZipFile(io.BytesIO(raw_zip)) as z:
        for name in z.namelist():
            with z.open(name) as f:
                for line in io.TextIOWrapper(f, encoding="utf-8", errors="replace", newline="\n"):
                    total += 1
                    cols = line.rstrip("\r\n").split("\t")
                    if len(cols) < N_COLS or LANG_MARK not in cols[25]:
                        continue
                    kept.append("\t".join(c if i in KEEP_COLS else "" for i, c in enumerate(cols[:N_COLS])))
                    if gcam_keep:
                        g = gcam_filter(cols[GCAM_COL], gcam_keep)
                        if g:
                            gcam.append(f"{cols[0]}\t{cols[1]}\t{g}")
    return total, kept, gcam


def _load_manifest(path: Path) -> dict[str, dict]:
    done = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                done[rec["ts"]] = rec
    return done


def estimate(ts_list: list[str], sample: int, seed: int = 1) -> dict:
    rng = random.Random(seed)
    picks = rng.sample(ts_list, min(sample, len(ts_list)))
    sizes = []
    for ts in picks:
        status, _, size = _request(BASE_URL.format(ts=ts), method="HEAD")
        if status == 200 and size:
            sizes.append(size)
    mean = sum(sizes) / len(sizes) if sizes else 0
    return {
        "fichiers": len(ts_list),
        "echantillon_mesure": len(sizes),
        "taille_moyenne_mo": round(mean / 1e6, 1),
        "volume_total_estime_go": round(mean * len(ts_list) / 1e9, 1),
    }


def _append(path: Path, lines: list[str]) -> None:
    if lines:
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(lines) + "\n")


def collect(ts_list: list[str], out_dir: Path, keep_raw: bool = False, max_files: int | None = None,
            log=print, gcam_keep: list[str] | None = None, gcam_only: bool = False) -> dict:
    """Collecte ; avec gcam_only, n'écrit que les fichiers GCAM et leur manifeste à part."""
    if gcam_only and not gcam_keep:
        raise ValueError("gcam_only demande une liste gcam_keep")
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_dir = out_dir / "bruts"
    manifest_path = out_dir / ("manifeste_gcam.jsonl" if gcam_only else "manifeste.jsonl")
    first = _load_manifest(out_dir / "manifeste.jsonl") if gcam_only else {}
    done = _load_manifest(manifest_path)
    todo = [ts for ts in ts_list if ts not in done]
    if max_files is not None:
        todo = todo[:max_files]
    stats = {"a_faire": len(todo), "telecharges": 0, "absents_404": 0, "lignes_fr": 0, "octets": 0}
    t0 = time.time()
    with manifest_path.open("a", encoding="utf-8") as man:
        for n, ts in enumerate(todo, 1):
            url = BASE_URL.format(ts=ts)
            status, data, _ = _request(url)
            rec = {"ts": ts, "url": url, "statut": status, "recupere_le": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")}
            if status == 200:
                total, kept, gcam = filter_french(data, gcam_keep)
                if not gcam_only:
                    _append(out_dir / f"{ts[:8]}.fr.gkg.csv", kept)
                _append(out_dir / f"{ts[:8]}.fr.gcam.csv", gcam)
                if keep_raw:
                    raw_dir.mkdir(exist_ok=True)
                    (raw_dir / f"{ts}.translation.gkg.csv.zip").write_bytes(data)
                rec.update(sha256=hashlib.sha256(data).hexdigest(), octets=len(data), lignes=total, lignes_fr=len(kept))
                if gcam_keep:
                    rec["lignes_gcam"] = len(gcam)
                if gcam_only:
                    prev = first.get(ts, {}).get("sha256")
                    rec["identique_premiere_collecte"] = None if prev is None else prev == rec["sha256"]
                stats["telecharges"] += 1
                stats["lignes_fr"] += len(kept)
                stats["octets"] += len(data)
            else:
                stats["absents_404"] += 1
            man.write(json.dumps(rec, ensure_ascii=False) + "\n")
            man.flush()
            if n % 20 == 0 or n == len(todo):
                el = time.time() - t0
                reste = el / n * (len(todo) - n)
                log(f"{n}/{len(todo)} fichiers, {stats['octets'] / 1e9:.2f} Go lus, "
                    f"{stats['lignes_fr']} articles en français, reste environ {reste / 60:.0f} min")
    return stats


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="collecte_gdelt", description=__doc__.split("\n\n")[0])
    ap.add_argument("--election", required=True)
    ap.add_argument("--fenetre", required=True, choices=["F1", "F2", "F3"])
    ap.add_argument("--sortie", default=str(DEFAULT_OUT))
    ap.add_argument("--estimer", action="store_true", help="mesure le volume sans rien télécharger")
    ap.add_argument("--max-fichiers", type=int)
    ap.add_argument("--garder-bruts", action="store_true")
    ap.add_argument("--gcam-seul", action="store_true",
                    help="repasse sur la fenêtre pour n'écrire que les comptages GCAM gardés")
    a = ap.parse_args(argv)

    bundle = config.load_bundle(config.DEFAULT_CONFIG_DIR)
    wins = [w for w in compute_windows(bundle["elections"]) if w.election == a.election and w.name == a.fenetre]
    if not wins:
        sys.exit(f"fenêtre inconnue : {a.election} {a.fenetre}")
    w = wins[0]
    ts_list = timestamps(w.start, w.end)
    print(f"{a.election} {a.fenetre} : {w.start:%d/%m/%Y} -> {w.end:%d/%m/%Y}, {len(ts_list)} fichiers possibles")
    if a.estimer:
        print(json.dumps(estimate(ts_list, 30), ensure_ascii=False, indent=2))
        return 0
    out = Path(a.sortie) / a.election / a.fenetre
    gcam_keep = bundle["sources"].get("gdelt", {}).get("gcam_garder")
    stats = collect(ts_list, out, a.garder_bruts, a.max_fichiers, gcam_keep=gcam_keep, gcam_only=a.gcam_seul)
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
