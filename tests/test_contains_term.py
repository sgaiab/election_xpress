import re
import unittest

from electionxpress.text import contains_term, fold


def reference(text: str, term: str) -> bool:
    return re.search(rf"(?<![\w-]){re.escape(fold(term))}(?![\w-])", text) is not None


class ContainsTermTest(unittest.TestCase):
    def test_same_result_as_regex(self):
        texts = [
            "la sortie du nucleaire et l'anti-nucleaire",
            "cessez-le-feu a gaza, pas de cessez-le-feu-bis",
            "le pouvoir d'achat au coeur du debat",
            "[CANDIDAT] parle de dette publique, 62 ans, 64-ans",
            "au total, totalenergies ; total",
            "",
        ]
        terms = ["nucleaire", "sortie du nucleaire", "cessez-le-feu", "pouvoir d'achat", "dette publique",
                 "62 ans", "64", "ans", "total", "totalenergies", "Énergie", "gaza", "feu"]
        for t in texts:
            for term in terms:
                self.assertEqual(contains_term(t, term), reference(t, term), (t, term))


if __name__ == "__main__":
    unittest.main()
