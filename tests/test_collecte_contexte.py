import json
import tempfile
import unittest
from pathlib import Path

from electionxpress import collecte_contexte as cc


class ContexteTest(unittest.TestCase):
    def test_manifeste_et_echec_isole(self):
        def fake_get(url):
            if "panne" in url:
                raise OSError("refusé")
            return b"donnees"
        out = Path(tempfile.mkdtemp())
        srcs = [{"nom": "a", "url": "https://x/a", "format": "csv"}, {"nom": "b", "url": "https://x/panne", "format": "xml"}]
        m = cc.collect(srcs, out, get=fake_get, today="2026-12-17", log=lambda *_: None)
        self.assertEqual([r["statut"] for r in m], ["ok", "echec"])
        self.assertEqual((out / "2026-12-17" / "a.csv").read_bytes(), b"donnees")
        lignes = (out / "2026-12-17" / "manifeste.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(json.loads(lignes[0])["octets"], 7)

    def test_configuration(self):
        cfg = json.loads((cc.RACINE / "config" / "sources.json").read_text(encoding="utf-8"))["contexte"]["sources"]
        noms = [s["nom"] for s in cfg]
        self.assertEqual(len(noms), len(set(noms)))
        self.assertTrue(all(s["url"].startswith("https://") and s["format"] for s in cfg))


if __name__ == "__main__":
    unittest.main()
