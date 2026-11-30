"""Kontrollkilde og gullsett - offline, ingen LLM, ingen BASE_URL, ingen produksjon.

Sikrer at det kontrollørene (NotebookLM + Claude) bygger på er ordrett lovtekst,
og at hvert vanskelig spørsmål har ordrett sitat, tre språk i samsvar, rotert fasit
og balanserte alternativer. Planlagte feil må faktisk være feil mot kilden.

Kjør:  python -m unittest backend.tests_local.test_kontrollkilde -v   (fra repo-roten)
"""
import hashlib
import json
import re
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KILDER = ROOT / "docs" / "kontroll" / "kilder"
GULL = json.loads((ROOT / "docs" / "kontroll" / "gullsett_vanskelige_sporsmal.json").read_text(encoding="utf-8"))
REGELBANK = json.loads((ROOT / "backend" / "regelbank.json").read_text(encoding="utf-8"))
FASIT_MD = (ROOT / "backend" / "docs" / "1_JURIDISK_TRAFIKKFASIT_2026.md").read_text(encoding="utf-8")

FILER = {
    "trafikkreglene": "trafikkreglene_1986-03-21-747.txt",
    "vegtrafikkloven": "vegtrafikkloven_1965-06-18-4.txt",
    "skiltforskriften": "skiltforskriften_2005-10-07-1219.txt",
}
LANGS = ("no", "th", "en")
BOKST = "ABCD"


def les(kilde):
    return (KILDER / FILER[kilde]).read_text(encoding="utf-8")


def paragraf(kilde, nr):
    """Tekst fra '§ nr.' til neste '§ ' på linjestart."""
    t = les(kilde)
    m = re.search(r"^§ %s\." % re.escape(str(nr)), t, re.M)
    assert m, f"§ {nr} finnes ikke i {kilde}"
    n = re.search(r"^§ \d+[a-z]?\.", t[m.end():], re.M)
    return t[m.start(): m.end() + (n.start() if n else len(t))]


def tall(s):
    return sorted(re.findall(r"\d+(?:[.,]\d+)?", s.replace(",", ".")))


def har_thai(s):
    return any(0x0E00 <= ord(c) < 0x0E80 for c in s)


def nr_i_paragraf(kilde, par, nr):
    """Tekst for ett nr. i en paragraf (fra '{nr}. ' på linjestart til neste nummer)."""
    t = paragraf(kilde, par)
    m = re.search(r"^\t?%d\. " % nr, t, re.M)
    assert m, f"nr. {nr} finnes ikke i § {par}"
    n = re.search(r"^\t?%d\. " % (nr + 1), t[m.end():], re.M)
    return t[m.start(): m.end() + (n.start() if n else len(t))]


class KildeTester(unittest.TestCase):
    def test_kildefiler_og_hash(self):
        for k, f in FILER.items():
            tekst = les(k)
            self.assertIn("Sist endret", tekst, k)
            h = (KILDER / (f + ".sha256")).read_text(encoding="utf-8").split()[0]
            self.assertEqual(hashlib.sha256(tekst.encode("utf-8")).hexdigest(), h, f"{k}: fil endret etter henting")

    def test_nokkelfakta_i_kilden(self):
        tr = les("trafikkreglene")
        self.assertIn("60 km i timen eller lavere har kjørende vikeplikt for buss", tr)
        self.assertNotIn("70 km i timen eller lavere har kjørende vikeplikt for buss", tr)
        self.assertIn("Anvisning gitt ved trafikklyssignal gjelder foran anvisning om vikeplikt", paragraf("trafikkreglene", 3))
        self.assertIn("0,2 promille", les("vegtrafikkloven"))
        sf = les("skiltforskriften")
        for linje in ("202\t202 Vikeplikt", "204\t204 Stopp", "206\t206 Forkjørsveg",
                      "208\t208 Slutt på forkjørsveg", "210\t210 Forkjørskryss"):
            self.assertIn(linje, sf)

    def test_regelbank_stemmer_med_kilden(self):
        fakta = REGELBANK["regler"]["bussregelen"]["fakta"]["no"]
        self.assertIn("60 km/t eller lavere", fakta)
        self.assertNotIn("70", fakta)  # 70 er husk-regel, aldri lovtekst
        self.assertIn("§ 7 nr. 5", REGELBANK["regler"]["bussregelen"]["kilde"])

    def test_fasitfila_har_ingen_kjente_feil(self):
        self.assertNotIn("bussregel (§7 nr. 4)", FASIT_MD)
        self.assertNotRegex(FASIT_MD, r"Forkjørsvei\*\*[^\n]*skilt 208")
        self.assertNotRegex(FASIT_MD, r"Slutt på forkjørsvei[^\n]*skilt 210")
        self.assertIn("skilt 206", FASIT_MD)


class GullsettTester(unittest.TestCase):
    def test_antall_og_unike_id(self):
        ids = [q["id"] for q in GULL["sporsmal"]]
        self.assertGreaterEqual(len(ids), 10)
        self.assertEqual(len(ids), len(set(ids)))

    def test_struktur_tre_sprak(self):
        for q in GULL["sporsmal"]:
            self.assertIn(q["fasit"], BOKST, q["id"])
            self.assertTrue(q["sitat"] and q["hjemmel"], q["id"])
            for lang in LANGS:
                d = q[lang]
                self.assertEqual(len(d["alternativer"]), 4, (q["id"], lang))
                self.assertEqual(len(set(d["alternativer"])), 4, (q["id"], lang))
                self.assertTrue(d["sporsmal"].strip() and d["forklaring"].strip(), (q["id"], lang))

    def test_sitater_er_ordrett_i_riktig_paragraf(self):
        for q in GULL["sporsmal"]:
            for s in q["sitat"]:
                self.assertIn(s["tekst"], paragraf(s["kilde"], s["paragraf"]), (q["id"], s["tekst"][:50]))
            sitert = {(s["kilde"], s["paragraf"]) for s in q["sitat"]}
            for h in q["hjemmel"]:
                self.assertIn((h["kilde"], h["paragraf"]), sitert, (q["id"], "hjemmel uten sitat"))

    def test_sprakrenhet(self):
        for q in GULL["sporsmal"]:
            for lang in ("no", "en"):
                d = q[lang]
                for s in [d["sporsmal"], d["forklaring"], *d["alternativer"]]:
                    self.assertFalse(har_thai(s), (q["id"], lang))
            d = q["th"]
            for s in [d["sporsmal"], *d["alternativer"]]:
                self.assertTrue(har_thai(s), (q["id"], "th", s))

    def test_tall_er_like_pa_alle_sprak(self):
        for q in GULL["sporsmal"]:
            no = q["no"]
            for lang in ("th", "en"):
                self.assertEqual(tall(q[lang]["sporsmal"]), tall(no["sporsmal"]), (q["id"], lang, "spørsmål"))
                for i in range(4):
                    self.assertEqual(tall(q[lang]["alternativer"][i]), tall(no["alternativer"][i]),
                                     (q["id"], lang, BOKST[i]))

    def test_fasit_roterer(self):
        c = Counter(q["fasit"] for q in GULL["sporsmal"])
        self.assertEqual(set(c), set(BOKST), c)
        self.assertLessEqual(max(c.values()) / len(GULL["sporsmal"]), 0.4, c)

    def test_fasit_er_ikke_systematisk_lengst_og_alternativene_er_balanserte(self):
        for lang in LANGS:
            lengst = 0
            for q in GULL["sporsmal"]:
                lens = [len(a) for a in q[lang]["alternativer"]]
                fasit = lens[BOKST.index(q["fasit"])]
                if fasit == max(lens) and lens.count(fasit) == 1:
                    lengst += 1
                self.assertLessEqual(max(lens) / min(lens), 1.6, (q["id"], lang, lens))
            self.assertLessEqual(lengst / len(GULL["sporsmal"]), 0.4, (lang, lengst))

    def test_ingen_hint_i_parentes_i_alternativer(self):
        for q in GULL["sporsmal"]:
            for lang in LANGS:
                for a in q[lang]["alternativer"]:
                    self.assertNotRegex(a, r"[(（]", (q["id"], lang, a))

    def test_ingen_forbudte_pastander_fra_regelbank(self):
        for q in GULL["sporsmal"]:
            for lang in LANGS:
                for pat in REGELBANK["forbudte_pastander"][lang]:
                    for s in (q[lang]["forklaring"], q[lang]["alternativer"][BOKST.index(q["fasit"])]):
                        self.assertIsNone(re.search(pat, s, re.I), (q["id"], lang, pat))


class PlantedeFeilTester(unittest.TestCase):
    P = {p["id"]: p for p in GULL["plantede_feil"]}

    def test_struktur(self):
        self.assertEqual(len(self.P), len(GULL["plantede_feil"]))
        status = Counter(p["forventet"] for p in GULL["plantede_feil"])
        self.assertTrue(set(status) <= {"OK", "MÅ RETTES", "FAGLIG FEIL"})
        self.assertGreaterEqual(status["OK"], 2)  # kontroller for falske alarmer
        self.assertGreaterEqual(status["FAGLIG FEIL"], 5)
        for p in GULL["plantede_feil"]:
            self.assertTrue(p["grunn"].strip(), p["id"])

    def test_plantede_feil_er_faktisk_feil_mot_kilden(self):
        tr, sf, vtl = les("trafikkreglene"), les("skiltforskriften"), les("vegtrafikkloven")
        # 01/11: riktig hjemmel er § 3 nr. 1 og § 7 nr. 5
        self.assertIn("trafikklyssignal gjelder foran anvisning om vikeplikt", paragraf("trafikkreglene", 3))
        self.assertNotIn("gjelder foran", paragraf("trafikkreglene", 2))  # § 2 sier ikke at lys går foran skilt
        nr4, nr5 = nr_i_paragraf("trafikkreglene", 7, 4), nr_i_paragraf("trafikkreglene", 7, 5)
        self.assertNotIn("buss", nr4.lower())  # bussregelen står ikke i nr. 4
        self.assertIn("buss", nr5)
        # 02: 60, ikke 70
        self.assertIn("60 km i timen", nr5)
        # 03: 206 er forkjørsveg, 208 er slutt
        self.assertIn("206\t206 Forkjørsveg", sf)
        self.assertIn("208\t208 Slutt på forkjørsveg", sf)
        # 07: 0,2 promille er grensen for «i alle tilfeller påvirket»
        self.assertIn("enn 0,2 promille", paragraf("vegtrafikkloven", 22))
        # 09: loven angir ikke sekunder for avstand
        self.assertNotIn("sekund", nr_i_paragraf("trafikkreglene", 5, 3))
        # 06: bussregelen gir vikeplikt for DEG, ikke fortrinn for bussen -> tvetydig alternativ er feil design
        self.assertIn("har kjørende vikeplikt for buss", nr5)

    def test_planter_er_ikke_kopier_av_riktig_gullsett_unntatt_ok(self):
        gull_sp = {q["no"]["sporsmal"] for q in GULL["sporsmal"]}
        for p in GULL["plantede_feil"]:
            sp = p.get("sporsmal", {}).get("sporsmal") if "sporsmal" in p else None
            if sp and p["forventet"] != "OK":
                self.assertNotIn(sp, gull_sp, p["id"])

    def test_ok_kontroller_er_identiske_med_gullsett(self):
        ok_no = self.P["PLANT-12"]["sporsmal"]
        g = next(q for q in GULL["sporsmal"] if q["id"] == "VANSK-006")
        self.assertEqual(ok_no["sporsmal"], g["no"]["sporsmal"])
        self.assertEqual(ok_no["alternativer"], g["no"]["alternativer"])
        ok_en = self.P["PLANT-13"]["sporsmal"]
        g9 = next(q for q in GULL["sporsmal"] if q["id"] == "VANSK-009")
        self.assertEqual(ok_en["alternativer"], g9["en"]["alternativer"])


if __name__ == "__main__":
    unittest.main()
