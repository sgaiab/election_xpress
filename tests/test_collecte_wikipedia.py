import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from electionxpress import collecte_wikipedia as cw
from electionxpress import config
from tests.helpers import temp_config


def fake_get(url):
    from urllib.parse import unquote
    url = unquote(url)
    if "api.php" in url:
        q = {"query": {
            "normalized": [],
            "redirects": [{"from": "La République en marche", "to": "Renaissance (parti)"}],
            "pages": {
                "1": {"title": "Emmanuel Macron", "redirects": []},
                "2": {"title": "Renaissance (parti)", "redirects": [{"title": "En marche"}]},
                "3": {"title": "Page absente", "missing": ""},
            }}}
        return 200, json.dumps(q).encode()
    if "/En_marche/" in url:
        items = [{"timestamp": "2017010100", "views": 5}]
    elif "/Renaissance_(parti)/" in url:
        items = [{"timestamp": "2017010100", "views": 1}, {"timestamp": "2017010200", "views": 2}]
    elif "/Emmanuel_Macron/" in url:
        items = [{"timestamp": "2017010200", "views": 100}]
    else:
        return 404, b""
    return 200, json.dumps({"items": items}).encode()


class WikipediaTest(unittest.TestCase):
    def bundle(self):
        b = config.load_bundle(temp_config())
        b["lexicons"]["masking"]["candidates"] = {"2017": ["Emmanuel|Macron"]}
        b["sources"]["wikipedia"]["pages"] = {"partis": ["La République en marche", "Page absente"], "themes": {}, "election": {}}
        b["sources"]["wikipedia"]["jours_avant_F1"] = 0
        return b

    def test_resolve_follows_renames_and_flags_missing(self):
        r = cw.resolve(["La République en marche", "Page absente"], "fr.wikipedia.org", get=fake_get)
        self.assertEqual(r["La République en marche"]["canonique"], "Renaissance (parti)")
        self.assertEqual(r["La République en marche"]["renvois"], ["En marche"])
        self.assertEqual(r["Page absente"]["statut"], "manquante")

    def test_collect_sums_page_and_redirects(self):
        out = Path(tempfile.mkdtemp())
        s = cw.collect("2017", self.bundle(), out, get=fake_get, pause=0, log=lambda *_: None)
        self.assertEqual(s["non_suivies"], 1)
        rows = [json.loads(l) for l in (out / "2017" / "vues.jsonl").read_text(encoding="utf-8").splitlines()]
        ren = {r["jour"]: r for r in rows if r["groupe"] == "parti"}
        first = min(ren)
        self.assertEqual(first, s["periode"][0])
        mac = {r["jour"]: r["vues"] for r in rows if r["groupe"] == "candidat"}
        self.assertEqual(len(mac), s["jours"])  # un jour par ligne, zéros compris
        man = [json.loads(l) for l in (out / "2017" / "manifeste.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual({m["role"] for m in man}, {"page", "renvoi"})

    def test_ongoing_election_stops_yesterday(self):
        out = Path(tempfile.mkdtemp())
        today = dt.date(2017, 3, 1)
        s = cw.collect("2017", self.bundle(), out, get=fake_get, pause=0, log=lambda *_: None, today=today)
        self.assertEqual(s["periode"][1], "2017-02-28")
        rows = [json.loads(l) for l in (out / "2017" / "vues.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertTrue(all(r["jour"] < today.isoformat() for r in rows))

    def test_sum_on_known_days(self):
        v, _ = cw.daily_views("Renaissance (parti)", dt.date(2017, 1, 1), dt.date(2017, 1, 2), "fr.wikipedia.org", "user", get=fake_get)
        r, _ = cw.daily_views("En marche", dt.date(2017, 1, 1), dt.date(2017, 1, 2), "fr.wikipedia.org", "user", get=fake_get)
        self.assertEqual((v["20170101"] + r.get("20170101", 0), v["20170102"]), (6, 2))


if __name__ == "__main__":
    unittest.main()
