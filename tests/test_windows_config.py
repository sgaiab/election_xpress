import datetime as dt
import json
import unittest

from electionxpress import config
from electionxpress.windows import assign_window, compute_windows
from tests.helpers import temp_config

D = dt.date


class WindowsTest(unittest.TestCase):
    def setUp(self):
        self.w = {(x.election, x.name): x for x in compute_windows(config.load_bundle(temp_config())["elections"])}

    def test_2017_matches_cadrage(self):
        self.assertEqual((self.w["2017", "F1"].start, self.w["2017", "F1"].end), (D(2017, 1, 8), D(2017, 3, 8)))
        self.assertEqual((self.w["2017", "F2"].start, self.w["2017", "F2"].end), (D(2017, 3, 9), D(2017, 4, 22)))
        self.assertEqual((self.w["2017", "F3"].start, self.w["2017", "F3"].end), (D(2017, 4, 23), D(2017, 5, 6)))

    def test_2022_matches_cadrage(self):
        self.assertEqual((self.w["2022", "F1"].start, self.w["2022", "F1"].end), (D(2021, 12, 26), D(2022, 2, 23)))
        self.assertEqual((self.w["2022", "F2"].start, self.w["2022", "F2"].end), (D(2022, 2, 24), D(2022, 4, 9)))
        self.assertEqual((self.w["2022", "F3"].start, self.w["2022", "F3"].end), (D(2022, 4, 10), D(2022, 4, 23)))

    def test_2027_official_dates(self):
        self.assertEqual((self.w["2027", "F1"].start, self.w["2027", "F1"].end), (D(2027, 1, 3), D(2027, 3, 3)))
        self.assertEqual((self.w["2027", "F2"].start, self.w["2027", "F2"].end), (D(2027, 3, 4), D(2027, 4, 17)))
        self.assertEqual((self.w["2027", "F3"].start, self.w["2027", "F3"].end), (D(2027, 4, 18), D(2027, 5, 1)))

    def test_second_round_day_excluded(self):
        self.assertIsNone(assign_window(D(2017, 5, 7), list(self.w.values())))
        self.assertEqual(assign_window(D(2017, 4, 23), list(self.w.values())).name, "F3")


class ConfigTest(unittest.TestCase):
    def setUp(self):
        self.dir = temp_config()

    def test_hash_ignores_key_order_layout_and_comments(self):
        b = config.load_bundle(self.dir)
        sha = config.bundle_sha256(b)
        p = self.dir / "meteors.json"
        data = json.loads(p.read_text(encoding="utf-8"))
        data["_note"] = "commentaire modifié"
        reordered = dict(reversed(list(data.items())))
        p.write_text(json.dumps(reordered, indent=7, ensure_ascii=True), encoding="utf-8")
        self.assertEqual(config.bundle_sha256(config.load_bundle(self.dir)), sha)

    def test_hash_changes_with_values(self):
        sha = config.bundle_sha256(config.load_bundle(self.dir))
        p = self.dir / "meteors.json"
        data = json.loads(p.read_text(encoding="utf-8"))
        data["peak_ratio"] = 6.0
        p.write_text(json.dumps(data), encoding="utf-8")
        self.assertNotEqual(config.bundle_sha256(config.load_bundle(self.dir)), sha)

    def test_freeze_is_idempotent_and_chained(self):
        e1 = config.freeze(self.dir, reason="v1", today="2026-12-07")
        self.assertEqual(config.freeze(self.dir, reason="encore", today="2026-12-08"), e1)
        p = self.dir / "meteors.json"
        data = json.loads(p.read_text(encoding="utf-8"))
        data["peak_ratio"] = 6.0
        p.write_text(json.dumps(data), encoding="utf-8")
        e2 = config.freeze(self.dir, reason="v2", today="2026-12-09")
        self.assertEqual(e2["previous"], e1["sha256"])
        self.assertEqual(config.bundle_sha256(config.load_frozen(e1["sha256"][:12], self.dir)), e1["sha256"])

    def test_tampered_frozen_file_is_detected(self):
        e = config.freeze(self.dir, reason="v1", today="2026-12-07")
        f = self.dir / "frozen" / e["file"]
        data = json.loads(f.read_text(encoding="utf-8"))
        data["meteors"]["peak_ratio"] = 99
        f.write_text(json.dumps(data), encoding="utf-8")
        with self.assertRaises(ValueError):
            config.load_frozen(e["sha256"], self.dir)


if __name__ == "__main__":
    unittest.main()
