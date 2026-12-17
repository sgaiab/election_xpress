import datetime as dt
import tempfile
import unittest
from pathlib import Path

from electionxpress import config
from electionxpress.sources import gdelt, rss, statements
from electionxpress.text import TOKEN_CANDIDAT, TOKEN_PARTI, Masker, fold, tokens
from tests.helpers import FIXTURES, gkg_row, temp_config, write_gkg


class MaskingTest(unittest.TestCase):
    def setUp(self):
        self.lex = config.load_bundle(temp_config())["lexicons"]

    def test_full_name_and_surname_get_one_token(self):
        m = Masker(self.lex, "2017")
        out = m.mask("Marine Le Pen répond à Le Pen et à Jean-Luc Mélenchon puis à melenchon")
        self.assertEqual(out.count(TOKEN_CANDIDAT), 4)
        self.assertNotIn("marine", out)
        self.assertNotIn("melenchon", out)

    def test_every_candidate_is_masked_identically(self):
        # Neutralité : chaque candidat, quel qu'il soit, devient exactement le même jeton.
        for year in ("2017", "2022"):
            m = Masker(self.lex, year)
            for c in self.lex["masking"]["candidates"][year]:
                first, last = c.split("|")
                self.assertEqual(m.mask(f"vote {first} {last} vote"), f"vote {TOKEN_CANDIDAT} vote", c)
                self.assertEqual(m.mask(f"vote {last} vote"), f"vote {TOKEN_CANDIDAT} vote", c)

    def test_acronyms_case_sensitive(self):
        m = Masker(self.lex, "2022")
        self.assertIn(TOKEN_PARTI, m.mask("Le PS et LFI"))
        self.assertEqual(m.mask("Les ps du texte"), "les ps du texte")  # texte avec majuscules : sigle exigé
        self.assertIn(TOKEN_PARTI, m.mask("le Rassemblement national"))

    def test_acronyms_in_lowercase_titles(self):
        # Titre tiré d'une adresse, tout en minuscules : les sigles sont cherchés en minuscules aussi.
        m = Masker(self.lex, "2017")
        self.assertEqual(m.mask("le fn et le ps face au vote"), f"le {TOKEN_PARTI} et le {TOKEN_PARTI} face au vote")

    def test_other_figures_masked_identically(self):
        from electionxpress.text import TOKEN_PERSONNALITE
        for year in ("2017", "2022"):
            m = Masker(self.lex, year)
            for c in self.lex["masking"]["other_figures"][year]:
                parts = c.split("|")
                self.assertEqual(m.mask(f"vote {parts[0]} {parts[1]} vote"), f"vote {TOKEN_PERSONNALITE} vote", c)
                alone = m.mask(f"vote {parts[1]} vote")
                if len(parts) > 2:
                    self.assertNotIn(TOKEN_PERSONNALITE, alone, c)  # nom seul = mot courant, non masqué
                else:
                    self.assertEqual(alone, f"vote {TOKEN_PERSONNALITE} vote", c)
        m = Masker(self.lex, "2017")
        self.assertEqual(m.mask("le poisson du jour"), "le poisson du jour")
        self.assertEqual(m.mask("Jadot et Hamon"), f"{TOKEN_PERSONNALITE} et {TOKEN_CANDIDAT}")

    def test_tokens(self):
        self.assertEqual(tokens(fold("L'entre-deux-tours, c'est l'été")), ["l'entre-deux-tours", "c'est", "l'ete"])


class GdeltTest(unittest.TestCase):
    def setUp(self):
        self.cfg = config.load_bundle(temp_config())["sources"]
        self.tmp = Path(tempfile.mkdtemp())
        self.rows = [
            gkg_row("1", "20170115083000", "https://www.lemonde.fr/politique/article/2017/01/15/le-pouvoir-d-achat-au-coeur-du-debat_5062.html", "Présidentielle : le &amp; débat",
                    themes="ELECTION,10;TAX_FNCACT,5;ELECTION,40", persons="emmanuel macron,3"),
            gkg_row("2", "20170116083000", "https://journal.example.ch/b", "Article traduit", translation="srclc:fra;eng:GT-FRA 1.0"),
            gkg_row("3", "20170117083000", "https://news.example.com/c", "English only"),
            "ligne\tcourte",
        ]

    def test_filters_and_fields(self):
        docs = list(gdelt.read_gkg([write_gkg(self.tmp / "x.gkg.csv", self.rows)], self.cfg))
        self.assertEqual([d.external_id for d in docs], ["1", "2"])
        d = docs[0]
        self.assertEqual(d.outlet, "lemonde.fr")
        self.assertEqual(d.title, "le pouvoir d'achat au coeur du debat")  # mots de l'adresse
        self.assertEqual(d.annotations["titre_page"], "Présidentielle : le & débat")  # gardé à part
        self.assertEqual(d.published_at, dt.datetime(2017, 1, 15, 8, 30, tzinfo=dt.timezone.utc))
        self.assertEqual(d.annotations["gdelt_themes"], "ELECTION;TAX_FNCACT")
        self.assertEqual(d.annotations["gdelt_tone"], "-2.5")
        self.assertEqual(d.text_kind, "title")
        self.assertIsNone(d.body)  # jamais de texte d'article

    def test_url_entities_removed(self):
        self.assertEqual(gdelt.url_words("https://x.fr/2017/02/frederic-fan-quand-on-le-connait-on-l-039-aime-123.html")[-2:],
                         ["on", "l'aime"])

    def test_short_url_is_not_analysed(self):
        docs = list(gdelt.read_gkg([write_gkg(self.tmp / "x.gkg.csv", self.rows)], self.cfg))
        self.assertEqual(docs[1].text_kind, "none")  # « /b » : pas de mots, même règle pour tous

    def test_url_words(self):
        w = gdelt.url_words
        self.assertEqual(w("https://www.leparisien.fr/elections/presidentielle/l-ecole-et-la-retraite-a-64-ans-12345678.php"),
                         ["l'ecole", "et", "la", "retraite", "a", "64", "ans"])
        self.assertEqual(w("https://www.20minutes.fr/politique/2071927-20170512-quels-sont-les-chantiers-du-quinquennat"),
                         ["quels", "sont", "les", "chantiers", "du", "quinquennat"])
        self.assertEqual(w("https://www.example.fr/article/123456"), [])

    def test_zip(self):
        z = write_gkg(self.tmp / "y.gkg.csv.zip", self.rows, zipped=True)
        self.assertEqual(len(list(gdelt.read_gkg([z], self.cfg))), 2)


class RssStatementsTest(unittest.TestCase):
    def setUp(self):
        b = config.load_bundle(temp_config())
        self.cfg, self.lex = b["sources"], b["lexicons"]

    def test_rss(self):
        docs = list(rss.read_feed_files([FIXTURES / "flux_exemple.xml"], self.cfg))
        self.assertEqual(len(docs), 2)
        self.assertEqual(docs[0].body, "Les prix du carburant et les salaires dominent les meetings.")
        self.assertEqual(docs[0].published_at, dt.datetime(2027, 1, 11, 7, 30, tzinfo=dt.timezone.utc))
        self.assertEqual(docs[0].outlet, "journal-fictif.fr")

    def test_atom(self):
        docs = list(rss.read_feed_files([FIXTURES / "atom_exemple.xml"], self.cfg))
        self.assertEqual(docs[0].external_id, "urn:fictif:1")
        self.assertEqual(docs[0].text_kind, "title_summary")

    def test_jsonl(self):
        docs = list(statements.read_jsonl(FIXTURES / "declarations_exemple.jsonl"))
        self.assertEqual([d.actor_group for d in docs], ["candidats", "candidats"])
        self.assertIn("déserts médicaux", docs[1].body)

    def test_vie_publique_filters_on_candidates_same_rule(self):
        tmp = Path(tempfile.mkdtemp()) / "vp.json"
        tmp.write_text(
            # Structure du vrai fichier DILA (vérifiée le 17/12/2026) : date « prononciation »,
            # intervenants = liste d'objets {nom, qualite}.
            '[{"id": 1, "titre": "Entretien", "prononciation": "2022-03-02", "url": "u1",'
            ' "intervenants": [{"nom": "Valérie Pécresse", "qualite": "Candidate"}]},'
            ' {"id": 2, "titre": "Entretien", "prononciation": "2022-03-02", "url": "u2",'
            ' "intervenants": [{"nom": "Un ministre", "qualite": "Ministre"}]},'
            ' {"id": 3, "titre": "Meeting", "prononciation": "2022-03-03", "url": "u3", "intervenants": ["Fabien Roussel"]}]',
            encoding="utf-8")
        docs = list(statements.read_vie_publique(tmp, self.cfg, self.lex, "2022"))
        self.assertEqual([d.external_id for d in docs], ["1", "3"])


if __name__ == "__main__":
    unittest.main()


class Candidates2027Test(unittest.TestCase):
    def test_every_2027_candidate_has_an_official_proof(self):
        import json
        from pathlib import Path
        m = json.loads(Path("config/lexicons.json").read_text(encoding="utf-8"))["masking"]
        names = {c.split("|")[1] for c in m["candidates"]["2027"]}
        preuves = m["_candidates_2027"]["preuves"]
        self.assertEqual(names, set(preuves))
        self.assertTrue(all(v["rang"] in (1, 2) for v in preuves.values()))  # seuil : rang 1 ou 2
        attente = {n.split()[-1] for n in m["_candidates_2027"]["en_attente"]["noms"]}
        self.assertFalse(names & attente)

    def test_complet_surname_matches_full_name_only_in_statements(self):
        import json, tempfile
        from electionxpress.sources import statements
        lex = {"masking": {"candidates": {"2027": ["Édouard|Philippe|complet", "Marine|Le Pen"]}}}
        src = {"statements": {"vie_publique_fields": {"id": "id", "title": "titre", "date": "date", "url": "url", "speakers": "intervenants"}}}
        recs = [{"id": 1, "titre": "a", "date": "2027-01-05", "url": "u1", "intervenants": "Philippe Martinez, syndicaliste"},
                {"id": 2, "titre": "b", "date": "2027-01-06", "url": "u2", "intervenants": "Édouard Philippe, candidat"},
                {"id": 3, "titre": "c", "date": "2027-01-07", "url": "u3", "intervenants": "Marine Le Pen"}]
        f = Path(tempfile.mkdtemp()) / "vp.json"
        f.write_text(json.dumps(recs), encoding="utf-8")
        got = [d.external_id for d in statements.read_vie_publique(f, src, lex, "2027")]
        self.assertEqual(got, ["2", "3"])
