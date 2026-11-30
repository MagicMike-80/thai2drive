"""Hent offisiell lovtekst fra Lovdata og lagre som kontrollkilde (ordrett).

Tørrkjøring er standard: viser tall og hash, skriver ingenting.
  python tools/hent_lovdata_kilde.py trafikkreglene            # tørrkjøring
  python tools/hent_lovdata_kilde.py trafikkreglene --skriv    # lagrer fil
  python tools/hent_lovdata_kilde.py alle --skriv

Hash-sjekk: hvis lagret fil finnes og innholdet er endret, rapporteres det som
ENDRET (lovendring eller sideendring) og må leses av Michael før kilden brukes.
Ingen produksjonsdata, ingen hemmeligheter, ingen LLM.
"""
import argparse
import datetime
import hashlib
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UT = ROOT / "docs" / "kontroll" / "kilder"

KILDER = {
    "trafikkreglene": ("https://lovdata.no/dokument/SF/forskrift/1986-03-21-747", "trafikkreglene_1986-03-21-747.txt"),
    "skiltforskriften": ("https://lovdata.no/dokument/SF/forskrift/2005-10-07-1219", "skiltforskriften_2005-10-07-1219.txt"),
    "vegtrafikkloven": ("https://lovdata.no/dokument/NL/lov/1965-06-18-4", "vegtrafikkloven_1965-06-18-4.txt"),
}

BLOKK = {"p", "div", "li", "h1", "h2", "h3", "h4", "tr", "br", "section", "article", "table"}


class Tekst(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ut, self.skjul, self.i_main = [], 0, 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "nav", "header", "footer", "noscript"):
            self.skjul += 1
        if tag == "main":
            self.i_main += 1
        if tag in BLOKK:
            self.ut.append("\n")
        if tag in ("td", "th"):
            self.ut.append("\t")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "header", "footer", "noscript") and self.skjul:
            self.skjul -= 1
        if tag == "main" and self.i_main:
            self.i_main -= 1
        if tag in BLOKK:
            self.ut.append("\n")

    def handle_data(self, d):
        if self.i_main and not self.skjul:
            self.ut.append(d)


def hent(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (kontrollkilde-sjekk)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def til_tekst(html):
    p = Tekst()
    p.feed(html)
    t = "".join(p.ut).replace("\xa0", " ")
    t = re.sub(r"[ \t]+\n", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    t = re.sub(r"🔗Del paragraf", "", t)
    return t.strip() + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kilde", choices=list(KILDER) + ["alle"])
    ap.add_argument("--skriv", action="store_true")
    a = ap.parse_args()
    navn = list(KILDER) if a.kilde == "alle" else [a.kilde]
    feil = 0
    for n in navn:
        url, fil = KILDER[n]
        tekst = til_tekst(hent(url))
        h = hashlib.sha256(tekst.encode("utf-8")).hexdigest()
        paragrafer = len(re.findall(r"^§ \d+[a-z]?\.", tekst, re.M))
        sist = re.search(r"Sist endret\s+(.+)", tekst)
        mål = UT / fil
        gammel = hashlib.sha256(mål.read_bytes()).hexdigest() if mål.exists() else None
        # sammenlign kun selve lovteksten, ikke hentedato i toppteksten
        status = "NY" if gammel is None else ("UENDRET" if gammel == h else "ENDRET")
        print(f"{n}: {len(tekst)} tegn, {paragrafer} paragrafer, sist endret: {sist.group(1) if sist else 'UKJENT'}, sha256={h[:16]}, status={status}")
        if paragrafer < 10 or "Sist endret" not in tekst:
            print("  FEIL: siden ser ikke ut som lovteksten (for få paragrafer eller mangler 'Sist endret'). Skriver ikke.")
            feil += 1
            continue
        if a.skriv:
            UT.mkdir(parents=True, exist_ok=True)
            mål.write_text(tekst, encoding="utf-8")
            (UT / (fil + ".sha256")).write_text(f"{h}  {fil}\nkilde: {url}\nhentet: {datetime.date.today()}\n", encoding="utf-8")
            print(f"  skrev {mål.relative_to(ROOT)}")
    return 1 if feil else 0


if __name__ == "__main__":
    sys.exit(main())
