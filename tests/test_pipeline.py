import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from electionxpress import classify, config, db, ingest, meteors
from electionxpress.sources import statements
from electionxpress.sources.base import Document
from electionxpress.windows import compute_windows
from tests.helpers import FIXTURES, temp_config

UTC = dt.timezone.utc


def doc(i, day, text, group="presse"):
    return Document(source_id="test", external_id=str(i), published_at=dt.datetime.combine(day, dt.time(12), UTC),
                    actor_group=group, text_kind="title", title=text)


class IngestClassifyTest(unittest.TestCase):
    def setUp(self):
        self.cfg_dir = temp_config()
        self.bundle = config.load_bundle(self.cfg_dir)
        self.conn = db.connect(Path(tempfile.mkdtemp()) / "t.sqlite")
        self.windows = compute_windows(self.bundle["elections"])

    def test_ingest_windows_and_duplicates(self):
        docs = list(statements.read_jsonl(FIXTURES / "declarations_exemple.jsonl"))
        s1 = ingest.ingest(self.conn, docs, self.windows)
        s2 = ingest.ingest(self.conn, docs, self.windows)
        self.assertEqual((s1["ajoutes"], s2["doublons"]), (2, 2))
        rows = self.conn.execute("SELECT election, window_name FROM documents ORDER BY doc_id").fetchall()
        self.assertEqual([tuple(r) for r in rows], [("2022", "F2"), ("2022", "F3")])

    def test_classify_requires_frozen_config(self):
        with self.assertRaises(RuntimeError):
            classify.classify_all(self.conn, self.bundle, config.bundle_sha256(self.bundle))

    def test_classifications_are_versioned(self):
        ingest.ingest(self.conn, statements.read_jsonl(FIXTURES / "declarations_exemple.jsonl"), self.windows)
        e1 = config.freeze(self.cfg_dir, reason="v1", today="2026-12-07")
        db.register_config(self.conn, e1)
        classify.classify_all(self.conn, self.bundle, e1["sha256"])
        rows = self.conn.execute("SELECT theme_main, theme_secondary, nuance_per_1000 FROM classifications ORDER BY doc_id").fetchall()
        self.assertEqual(rows[0]["theme_main"], 14)          # logement
        self.assertEqual(rows[1]["theme_main"], 9)           # santé
        self.assertEqual(rows[1]["theme_secondary"], 4)      # dette
        self.assertGreater(rows[0]["nuance_per_1000"], 0)
        # Re-lancer ne duplique rien ; une nouvelle version de config ajoute ses propres lignes.
        self.assertEqual(classify.classify_all(self.conn, self.bundle, e1["sha256"])["classes"], 0)
        p = self.cfg_dir / "themes.json"
        t = json.loads(p.read_text(encoding="utf-8"))
        t["themes"]["14"]["keywords"].append("hlm")
        p.write_text(json.dumps(t, ensure_ascii=False), encoding="utf-8")
        e2 = config.freeze(self.cfg_dir, reason="v2", today="2026-12-08")
        db.register_config(self.conn, e2)
        classify.classify_all(self.conn, config.load_bundle(self.cfg_dir), e2["sha256"])
        n = self.conn.execute("SELECT COUNT(DISTINCT config_sha256) FROM classifications").fetchone()[0]
        self.assertEqual(n, 2)

    def test_energy_and_war_themes(self):
        t = self.bundle["themes"]
        pick = lambda s: classify.pick_themes(classify.theme_scores(s, t))[0]
        self.assertEqual(pick("la sortie du nucleaire et les reacteurs epr"), 16)
        self.assertEqual(pick("les profits de totalenergies et le prix du petrole"), 16)
        self.assertEqual(pick("la guerre en ukraine et la russie"), 17)
        self.assertEqual(pick("gaza, israel et la palestine"), 17)
        self.assertEqual(pick("le parquet national financier ouvre une enquete preliminaire sur des emplois fictifs"), 18)
        self.assertEqual(pick("le revenu universel en debat"), 2)
        self.assertNotEqual(pick("au total, les meetings se multiplient"), 16)  # « total » seul ne compte pas

    def test_press_corpus_a_includes_candidate_mentions(self):
        from electionxpress.classify import is_corpus_a
        from electionxpress.text import Masker
        b = config.load_bundle(temp_config())
        m = Masker(b["lexicons"], "2017")
        t = m.mask("hamon veut taxer les robots")
        self.assertTrue(is_corpus_a(t, b["lexicons"], "gdelt"))
        self.assertTrue(is_corpus_a(t, b["lexicons"], "rss"))
        self.assertFalse(is_corpus_a(t, b["lexicons"], "x"))  # autres sources : mot électoral exigé
        self.assertFalse(is_corpus_a(m.mask("valls veut taxer les robots"), b["lexicons"], "gdelt"))

    def test_corpus_a(self):
        lex = self.bundle["lexicons"]
        self.assertTrue(classify.is_corpus_a("le second tour approche", lex))
        self.assertFalse(classify.is_corpus_a("un candidat au bac", lex))


class MeteorsTest(unittest.TestCase):
    P = {"median_floor": 0.0005, "peak_ratio": 5.0, "max_peak_days": 3, "fall_ratio": 1.5}

    def test_rule(self):
        base = [0.0] * 20
        spike = base[:5] + [0.4, 0.5] + base[7:]
        self.assertTrue(meteors.is_meteor(spike, self.P)[0])
        persistent = [0.3] * 20
        self.assertFalse(meteors.is_meteor(persistent, self.P)[0])
        comes_back = spike[:15] + [0.4] + spike[16:]
        self.assertFalse(meteors.is_meteor(comes_back, self.P)[0])
        too_late = base[:18] + [0.5, 0.5]
        self.assertFalse(meteors.is_meteor(too_late, self.P)[0])

    def test_end_to_end_with_source_tracing(self):
        cfg_dir = temp_config()
        p = cfg_dir / "meteors.json"
        m = json.loads(p.read_text(encoding="utf-8"))
        m.update({"placebo_runs": 30, "min_total_docs": 3})
        p.write_text(json.dumps(m), encoding="utf-8")
        bundle = config.load_bundle(cfg_dir)
        conn = db.connect(Path(tempfile.mkdtemp()) / "m.sqlite")
        windows = compute_windows(bundle["elections"])
        start = dt.date(2017, 1, 8)
        docs, i = [], 0
        for k in range(119):  # toute la période 2017
            day = start + dt.timedelta(days=k)
            for j in range(4):
                i += 1
                docs.append(doc(i, day, f"actualite generale numero {j} du jour"))
            if 30 <= k <= 33:  # flambée d'une idée, lancée par la presse, reprise par les candidats
                i += 1
                docs.append(doc(i, day, "le cheque carburant revient"))
                i += 1
                docs.append(doc(i, day, "nous voulons le cheque carburant", group="candidats"))
            if k == 31:
                i += 1
                docs.append(doc(i, day, "Fillon parle encore de Fillon"))
        ingest.ingest(conn, docs, windows)
        e = config.freeze(cfg_dir, reason="test", today="2026-12-07")
        db.register_config(conn, e)
        s = meteors.detect(conn, bundle, e["sha256"], "2017")
        units = {r["unit"]: r for r in conn.execute("SELECT * FROM meteors WHERE run_id = ?", (s["run_id"],))}
        self.assertIn("cheque carburant", units)
        self.assertEqual(units["cheque carburant"]["peak_start"], "2017-02-07")
        first = json.loads(units["cheque carburant"]["first_seen_json"])
        self.assertEqual(set(first), {"presse", "candidats"})
        self.assertNotIn("actualite generale", units)  # présent tous les jours : pas un météore
        self.assertFalse(any("candidat" in u for u in units))  # jamais d'expression avec un nom masqué
        self.assertIn("placebo_p", s)


if __name__ == "__main__":
    unittest.main()
