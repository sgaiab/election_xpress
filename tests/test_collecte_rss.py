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


SM1 = b"""<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>https://cand.fr/actualites/discours-a-orleans</loc></url>
<url><loc>https://cand.fr/mentions-legales</loc></url>
<url><loc>https://cand.fr/actualites/plan-pour-le-logement</loc><lastmod>2026-12-01</lastmod></url>
</urlset>"""
SM2 = SM1.replace(b"</urlset>", b"<url><loc>https://cand.fr/actualites/reforme-des-retraites</loc></url></urlset>")
SMF = [{"media": "cand.fr", "candidat": "X", "organisation": "site de campagne", "type": "actualites",
        "format": "sitemap", "filtre": "/actualites/", "intervalle_minutes": 60, "url": "https://cand.fr/sitemap.xml"}]


class SitemapTest(unittest.TestCase):
    def test_first_read_marks_existing_pages_then_new_pages_are_dated(self):
        out = Path(tempfile.mkdtemp())
        pages = iter([SM1, SM2])
        fetch = lambda url: (200, next(pages))
        t1 = dt.datetime(2026, 12, 17, 10, 3, tzinfo=dt.timezone.utc)
        r1 = cr.poll(SMF, out, 600, fetch=fetch, now=t1)
        self.assertEqual(r1["nouveaux"], 2)  # mentions légales écartées par le filtre
        rows = [json.loads(l) for l in (out / "2026-12-17.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertTrue(all(r["anterieur_collecte"] for r in rows))
        self.assertEqual(rows[0]["titre"], "discours a orleans")
        self.assertEqual((rows[1]["date"], rows[0]["date"]), ("2026-12-01", ""))
        self.assertEqual(rows[0]["candidat"], "X")
        t2 = dt.datetime(2026, 12, 17, 11, 5, tzinfo=dt.timezone.utc)
        r2 = cr.poll(SMF, out, 600, fetch=fetch, now=t2)
        self.assertEqual(r2["nouveaux"], 1)
        last = json.loads((out / "2026-12-17.jsonl").read_text(encoding="utf-8").splitlines()[-1])
        self.assertEqual(last["titre"], "reforme des retraites")
        self.assertNotIn("anterieur_collecte", last)

    def test_interval_skips_sitemap_between_hours(self):
        out = Path(tempfile.mkdtemp())
        called = []
        fetch = lambda url: called.append(url) or (200, SM1)
        cr.poll(SMF, out, 600, fetch=fetch, now=dt.datetime(2026, 12, 17, 10, 33, tzinfo=dt.timezone.utc), write=False)
        self.assertEqual(called, [])
        cr.poll(SMF, out, 600, fetch=fetch, now=dt.datetime(2026, 12, 17, 10, 33, tzinfo=dt.timezone.utc), write=False, force=True)
        self.assertEqual(len(called), 1)

    def test_failed_first_read_does_not_initialise(self):
        out = Path(tempfile.mkdtemp())
        cr.poll(SMF, out, 600, fetch=lambda url: (503, b""), now=dt.datetime(2026, 12, 17, 10, 0, tzinfo=dt.timezone.utc))
        self.assertFalse((out / "plans_initialises.txt").exists())

    def test_sitemap_index_is_refused(self):
        idx = b'<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><sitemap><loc>https://cand.fr/a.xml</loc></sitemap></sitemapindex>'
        r = cr.poll(SMF, Path(tempfile.mkdtemp()), 600, fetch=lambda url: (200, idx),
                    now=dt.datetime(2026, 12, 17, 10, 0, tzinfo=dt.timezone.utc), write=False)
        self.assertIn("index de plans", r["detail"][0]["erreur"])


class RepairTest(unittest.TestCase):
    def test_truncated_sitemap_keeps_complete_blocks(self):
        rec = {}
        items = cr._read_items(SM2[:-40], SMF[0], rec)
        self.assertEqual([i["title"] for i in items], ["discours a orleans", "plan pour le logement"])
        self.assertIn("blocs <url>", rec["avertissement"])

    def test_undeclared_prefix_in_feed(self):
        bad = FEED1.replace(b"<pubDate>Sun", b'<media:content url="x"/><pubDate>Sun')
        rec = {}
        items = cr._read_items(bad, {"url": "u"}, rec)
        self.assertEqual(len(items), 2)
        self.assertIn("préfixes", rec["avertissement"])


NEWS = """<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
 xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">
<url><loc>https://media.fr/actu/article-123</loc><news:news><news:publication><news:name>M</news:name><news:language>fr</news:language></news:publication>
<news:publication_date>2026-12-17T20:31:00+01:00</news:publication_date><news:title>Le vrai titre, avec ponctuation</news:title></news:news></url>
</urlset>""".encode()


class NewsSitemapTest(unittest.TestCase):
    def test_news_title_and_publication_date_are_used(self):
        rec = {}
        items = cr._read_items(NEWS, {"url": "u", "format": "sitemap"}, rec)
        self.assertEqual(items[0]["title"], "Le vrai titre, avec ponctuation")
        self.assertEqual(items[0]["date"], "2026-12-17T20:31:00+01:00")
        self.assertEqual(items[0]["_titre_source"], "plan")
        self.assertIsNotNone(rss._parse_date(items[0]["date"]))
