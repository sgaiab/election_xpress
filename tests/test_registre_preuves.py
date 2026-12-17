import json
import unittest
from pathlib import Path

from electionxpress import registre_preuves as r


class RegistreTest(unittest.TestCase):
    def test_registre_a_jour(self):
        """Le registre publié doit être celui que donne la configuration (le régénérer sinon)."""
        lex = json.loads((r.RACINE / "config" / "lexicons.json").read_text(encoding="utf-8"))
        src = json.loads((r.RACINE / "config" / "sources.json").read_text(encoding="utf-8"))
        self.assertEqual(r.build(lex, src), r.SORTIE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
