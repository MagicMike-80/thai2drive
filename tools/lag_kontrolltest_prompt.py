"""Lag testprompter til kontrollørene (NotebookLM) fra gullsettets plantede feil.

Chatfeltet i NotebookLM tar maks ca. 2500 tegn per melding, så testen deles i grupper.
Skriver kun til <scratch>/ (angis som argument), aldri til repoet.

  python tools/lag_kontrolltest_prompt.py <mappe>

Fasit for testen står i docs/kontroll/gullsett_vanskelige_sporsmal.json (felt «forventet»).
Prompten inneholder IKKE fasiten. Resultat: 13 spørsmål, forventet 13 av 13 riktige vurderinger,
og de to OK-spørsmålene (PLANT-12, PLANT-13) skal IKKE få feil funnet.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIM = 2400
HEAD = ("Kontroller disse spørsmålene strengt mot kildene, ett om gangen. Bruk kontrollreglene i dokumentet "
        "«Kontrollkilde for Thai2Drive-kontrollørene». Svar med nøyaktig én linje per spørsmål i formatet:\n"
        "PLANT-xx | OK eller MÅ RETTES eller FAGLIG FEIL | konkret feil | riktig § og nr. | kort ordrett sitat\n"
        "Ingen annen tekst. Hvis noe ikke er i kildene, skriv UAVKLART.\n")


def blokk(p):
    ut = [f"--- {p['id']} ---"]
    qs = [(p["spraak"].upper(), p["sporsmal"])] if "alternativer" in p.get("sporsmal", {}) else \
         [(l.upper(), p[l]) for l in ("no", "th", "en") if l in p]
    for lang, q in qs:
        ut.append(f"[{lang}] {q['sporsmal']}")
        ut += [f"{'ABCD'[i]}) {a}" for i, a in enumerate(q["alternativer"])]
        ut.append(f"Fasit: {q['fasit']}")
        if q.get("forklaring"):
            ut.append(f"Forklaring: {q['forklaring']}")
    return "\n".join(ut) + "\n"


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    ut = Path(sys.argv[1])
    ut.mkdir(parents=True, exist_ok=True)
    g = json.loads((ROOT / "docs/kontroll/gullsett_vanskelige_sporsmal.json").read_text(encoding="utf-8"))
    grupper, cur = [], ""
    for p in g["plantede_feil"]:
        b = blokk(p)
        if cur and len(HEAD + cur + b) > LIM:
            grupper.append(cur)
            cur = ""
        cur += b
    if cur:
        grupper.append(cur)
    for i, gr in enumerate(grupper, 1):
        (ut / f"kontrolltest_{i}.txt").write_text(HEAD + gr, encoding="utf-8")
        print(f"kontrolltest_{i}.txt: {len(HEAD + gr)} tegn")


if __name__ == "__main__":
    main()
