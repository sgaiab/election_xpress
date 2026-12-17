import datetime as dt
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from electionxpress import collecte_gdelt as cg
from electionxpress import config
from electionxpress.sources import gdelt
from tests.helpers import gkg_row, temp_config


def fake_zip(rows):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("x.translation.gkg.csv", "\n".join(rows) + "\n")
    return buf.getvalue()


GCAM = "wc:300,nwc:280,c5.55:4,c5.58:2,c9.1:7,c36.20:3,c24.3:12,v24.3:5.81,c2.1:9"
ROWS = [
    gkg_row("a", "20170108000000", "https://www.lemonde.fr/1", "Titre en français", translation="srclc:fra;eng:GT-FRA 1.0",
            gcam=GCAM),
    gkg_row("b", "20170108000000", "https://www.elpais.es/2", "Titulo", translation="srclc:spa;eng:GT-SPA 1.0"),
    gkg_row("c", "20170108000000", "https://www.lesoir.be/3", "Autre titre", translation="srclc:fra;eng:GT-FRA 1.0"),
]


class CollecteTest(unittest.TestCase):
    def test_timestamps_cover_whole_days(self):
        ts = cg.timestamps(dt.date(2017, 1, 8), dt.date(2017, 1, 9))
        self.assertEqual(len(ts), 2 * 96)
        self.assertEqual((ts[0], ts[-1]), ("20170108000000", "20170109234500"))

    def test_filter_keeps_only_french(self):
        total, kept, gcam = cg.filter_french(fake_zip(ROWS))
        self.assertEqual(total, 3)
        self.assertEqual([k.split("\t")[0] for k in kept], ["a", "c"])
        self.assertTrue(all(len(k.split("\t")) == 27 for k in kept))
        self.assertEqual(gcam, [])
        self.assertEqual(kept[0].split("\t")[17], "")  # colonne GCAM jamais gardée entière

    def test_gcam_filter_keeps_listed_entries_only(self):
        keep = ["wc", "nwc", "c5", "c36", "c24.3", "v24.3"]
        self.assertEqual(cg.gcam_filter(GCAM, keep),
                         "wc:300,nwc:280,c5.55:4,c5.58:2,c36.20:3,c24.3:12,v24.3:5.81")
        # « c5 » ne doit pas attraper « c50.x », ni « c2 » quand il n'est pas listé
        self.assertEqual(cg.gcam_filter("c50.1:3,c5.1:2,c2.1:1", ["c5"]), "c5.1:2")
        self.assertEqual(cg.gcam_filter("", keep), "")

    def test_gcam_only_second_pass(self):
        out = Path(tempfile.mkdtemp())
        data = fake_zip(ROWS)
        changed = fake_zip(ROWS[:1])
        ts = cg.timestamps(dt.date(2017, 1, 8), dt.date(2017, 1, 8))[:2]
        with mock.patch.object(cg, "_request", lambda url, method="GET", tries=4: (200, data, len(data))):
            cg.collect(ts, out, log=lambda *_: None)
        before = (out / "20170108.fr.gkg.csv").read_bytes()
        self.assertFalse((out / "20170108.fr.gcam.csv").exists())
        seq = iter([data, changed])
        with mock.patch.object(cg, "_request", lambda url, method="GET", tries=4: (200, (d := next(seq)), len(d))):
            s = cg.collect(ts, out, log=lambda *_: None, gcam_keep=["wc", "c5"], gcam_only=True)
        self.assertEqual(s["telecharges"], 2)
        self.assertEqual((out / "20170108.fr.gkg.csv").read_bytes(), before)  # extrait principal intact
        lines = (out / "20170108.fr.gcam.csv").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines, ["a\t20170108000000\twc:300,c5.55:4,c5.58:2"] * 2)
        man = [json.loads(l) for l in (out / "manifeste_gcam.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual([m["identique_premiere_collecte"] for m in man], [True, False])
        self.assertEqual([m["lignes_gcam"] for m in man], [1, 1])
        with self.assertRaises(ValueError):
            cg.collect(ts, out, gcam_only=True)

    def test_collect_resumes_and_extract_is_readable(self):
        out = Path(tempfile.mkdtemp())
        data = fake_zip(ROWS)
        calls = []

        def fake_request(url, method="GET", tries=4):
            calls.append(url)
            return (404, b"", 0) if url.endswith("001500.translation.gkg.csv.zip") else (200, data, len(data))

        ts = cg.timestamps(dt.date(2017, 1, 8), dt.date(2017, 1, 8))[:3]
        with mock.patch.object(cg, "_request", fake_request):
            s1 = cg.collect(ts, out, log=lambda *_: None)
            s2 = cg.collect(ts, out, log=lambda *_: None)
        self.assertEqual((s1["telecharges"], s1["absents_404"], s1["lignes_fr"]), (2, 1, 4))
        self.assertEqual(s2["a_faire"], 0)  # reprise : rien n'est retéléchargé
        self.assertEqual(len(calls), 3)
        man = [json.loads(l) for l in (out / "manifeste.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(man[0]["sha256"]), 64)
        self.assertFalse((out / "bruts").exists())  # bruts non gardés par défaut
        cfg = config.load_bundle(temp_config())["sources"]
        docs = list(gdelt.read_gkg([out / "20170108.fr.gkg.csv"], cfg))
        self.assertEqual(len(docs), 4)  # doublons d'identifiants : écartés plus tard à l'ingestion
        self.assertEqual({d.lang for d in docs}, {"fr"})
        self.assertEqual({d.annotations["liste_medias"] for d in docs}, {"1", "0"})


if __name__ == "__main__":
    unittest.main()
