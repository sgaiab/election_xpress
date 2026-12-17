import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from electionxpress import collecte_rss as cr
from electionxpress import config
from electionxpress.sources import rss
from tests.helpers import temp_config

FEED1 = b"""<?xml version="1.0"?><rss version="2.0"><channel><title>T</title>
<item><title>Premier titre</title><link>https://ex.fr/a</link><description>&lt;p&gt;Resume un&lt;/p&gt;</description>
<pubDate>Sun, 03 Jan 2027 08:00:00 +0100</pubDate></item>
<item><title>Sans date</title><link>https://ex.fr/b</link></item>
</channel></rss>"""
FEED2 = FEED1.replace(b"</channel>", b"<item><title>Nouveau</title><link>https://ex.fr/c</link></item></channel>")
FEEDS = [{"media": "ex.fr", "type": "une", "url": "https://ex.fr/rss"},
         {"media": "ko.fr", "type": "une", "url": "https://ko.fr/rss"}]


class CollecteRssTest(unittest.TestCase):
    def test_poll_keeps_only_new_items_and_logs_every_feed(self):
        out = Path(tempfile.mkdtemp())
        t = dt.datetime(2027, 1, 3, 7, 10, tzinfo=dt.timezone.utc)
        pages = iter([FEED1, FEED2])

        def fetch(url):
            return (200, next(pages)) if url.startswith("https://ex.fr") else (403, b"")

        r1 = cr.poll(FEEDS, out, 600, fetch=fetch, now=t)
        r2 = cr.poll(FEEDS, out, 600, fetch=fetch, now=t + dt.timedelta(minutes=10))
        self.assertEqual((r1["nouveaux"], r2["nouveaux"]), (2, 1))
        self.assertEqual(r1["en_echec"], 1)
        rows = [json.loads(l) for l in (out / "2027-01-03.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual([r["titre"] for r in rows], ["Premier titre", "Sans date", "Nouveau"])
        self.assertEqual(rows[0]["resume"], "Resume un")
        man = [json.loads(l) for l in (out / "manifeste" / "2027-01-03.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(man), 4)
        self.assertEqual(man[1]["statut"], 403)
        self.assertEqual(len(man[0]["sha256"]), 64)

        cfg = config.load_bundle(temp_config())["sources"]
        docs = list(rss.read_collected([out / "2027-01-03.jsonl"], cfg))
        self.assertEqual(len(docs), 3)
        self.assertEqual(docs[0].published_at, dt.datetime(2027, 1, 3, 7, 0, tzinfo=dt.timezone.utc))
        self.assertEqual(docs[1].annotations["date_source"], "premiere_collecte")
        self.assertEqual(docs[1].published_at, t)

    def test_dry_run_writes_nothing(self):
        out = Path(tempfile.mkdtemp())
        cr.poll(FEEDS[:1], out, 600, fetch=lambda u: (200, FEED1), write=False)
        self.assertEqual(list(out.iterdir()), [])

    def test_config_lists_feeds_with_same_rule(self):
        cfg = config.load_bundle(temp_config())["sources"]["rss"]
        self.assertTrue(all(f["type"] in ("une", "politique") for f in cfg["flux"]))
        medias = {f["media"] for f in cfg["flux"]}
        self.assertTrue(all(any(f["media"] == m and f["type"] == "une" for f in cfg["flux"]) for m in medias))


if __name__ == "__main__":
    unittest.main()
