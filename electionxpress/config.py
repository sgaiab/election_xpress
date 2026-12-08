"""Chargement, empreinte SHA-256 et figeage de la configuration.

Toute la configuration (fichiers JSON de config/, hors dossier frozen/) forme un « paquet ».
Son empreinte est calculée sur une sérialisation canonique : la même configuration donne
toujours la même empreinte, quel que soit l'ordre des clés ou la mise en forme du fichier.
Les clés commençant par « _ » (commentaires) sont exclues de l'empreinte.
"""

from __future__ import annotations

import datetime as _dt
import hashlib
import json
from pathlib import Path

DEFAULT_CONFIG_DIR = Path(__file__).resolve().parent.parent / "config"


def _strip_comments(obj):
    if isinstance(obj, dict):
        return {k: _strip_comments(v) for k, v in obj.items() if not k.startswith("_")}
    if isinstance(obj, list):
        return [_strip_comments(v) for v in obj]
    return obj


def load_bundle(config_dir: Path | str = DEFAULT_CONFIG_DIR) -> dict:
    """Charge tous les fichiers *.json de config_dir (non récursif), indexés par nom sans extension."""
    config_dir = Path(config_dir)
    bundle = {}
    for path in sorted(config_dir.glob("*.json")):
        with path.open(encoding="utf-8") as f:
            bundle[path.stem] = json.load(f)
    if not bundle:
        raise FileNotFoundError(f"aucun fichier de configuration dans {config_dir}")
    return bundle


def canonical_json(bundle: dict) -> str:
    return json.dumps(_strip_comments(bundle), sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def bundle_sha256(bundle: dict) -> str:
    return hashlib.sha256(canonical_json(bundle).encode("utf-8")).hexdigest()


def freeze(config_dir: Path | str = DEFAULT_CONFIG_DIR, reason: str = "", today: str | None = None) -> dict:
    """Fige la configuration courante : copie horodatée dans config/frozen/ et ligne dans le manifeste.

    Ne réécrit jamais une version déjà figée. Renvoie l'entrée du manifeste.
    """
    config_dir = Path(config_dir)
    bundle = load_bundle(config_dir)
    sha = bundle_sha256(bundle)
    frozen_dir = config_dir / "frozen"
    frozen_dir.mkdir(exist_ok=True)
    manifest_path = frozen_dir / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else []
    for entry in manifest:
        if entry["sha256"] == sha:
            return entry
    today = today or _dt.date.today().isoformat()
    filename = f"{today}_{sha[:12]}.json"
    (frozen_dir / filename).write_text(
        json.dumps(bundle, sort_keys=True, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    entry = {
        "sha256": sha,
        "frozen_on": today,
        "file": filename,
        "reason": reason,
        "previous": manifest[-1]["sha256"] if manifest else None,
    }
    manifest.append(entry)
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return entry


def load_frozen(sha: str, config_dir: Path | str = DEFAULT_CONFIG_DIR) -> dict:
    """Recharge une version figée et vérifie que son empreinte est intacte."""
    frozen_dir = Path(config_dir) / "frozen"
    manifest = json.loads((frozen_dir / "manifest.json").read_text(encoding="utf-8"))
    matches = [e for e in manifest if e["sha256"].startswith(sha)]
    if len(matches) != 1:
        raise KeyError(f"version figée introuvable ou ambiguë : {sha}")
    entry = matches[0]
    bundle = json.loads((frozen_dir / entry["file"]).read_text(encoding="utf-8"))
    actual = bundle_sha256(bundle)
    if actual != entry["sha256"]:
        raise ValueError(f"fichier figé modifié : attendu {entry['sha256']}, obtenu {actual}")
    return bundle
