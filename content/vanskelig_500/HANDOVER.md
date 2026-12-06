# HANDOVER – 500 vanskelige teorispørsmål (T2D fagkontroll)
Oppdatert: 2026-12-06. Branch: `claude/t2d-fagkontroll-500-questions-enx9i3`. Draft PR: MagicMike-80/thai2drive#68.

## 1. Oppdrag (Michaels ord)
Lage 500 vanskelige teorispørsmål (thai/norsk/engelsk), starte t2d-fagkontroll, legge dem inn i Admin. Chatte med «første man» (NotebookLM «Thai2Drive Prøvespørsmål») om ideer. Michael tar stikkprøve på spørsmål og svar (riktig svar spredt over A–D). Når spørsmålene er live, lager Codex bilder fra `bildebrief`.
Michaels kvalitetskriterium: det skal være soleklart at kun ett svar er riktig; de andre kan være ok så lenge de ikke er helt useriøse.

## 2. Status (ærlig)
| Del | Status |
|---|---|
| 500 spørsmål skrevet, validert (`validate.py`), 125 fasit på hver av A–D | TESTET (lokalt validator) |
| Lagt inn i produksjons-DB som inaktive utkast (2224 → 2724, batch `vanskelig_500_2026-12-05`) | IMPLEMENTERT i Admin, kjørt av Michael på egen PC. Ikke aktive. |
| 6 useriøse feilalternativer byttet (VQ-02-06, 02-13, 02-27, 02-31, 05-27, 05-28) | Kun i filer/PR. IKKE i DB. |
| 3 faglige spørsmål åpne: VQ-01-49, VQ-08-36, VQ-10-16 | UKJENT |
| 313 av 500 `kilde`-felt «paragraf ikke verifisert»; skiltnumre fra hukommelsen | UKJENT |
| Thai-tekst gjennomlest av morsmålsleser | IKKE gjort |
| NotebookLM-chat om ideer | IKKE gjort (Claude har ikke tilgang) |
| Michaels stikkprøve | IKKE gjort |
| Aktivering/live | IKKE godkjent. Krever at Michael skriver GODKJENT for konkret omfang. |

## 3. Filer (alle i `content/vanskelig_500/` om ikke annet)
- `sporsmal_500_ferdig.json` – endelige 500 (aktiv=false, review_status `UTKAST_VENTER_MICHAEL`)
- `stikkprove_ark.csv` – arket Michael fyller ut (OK/FEIL/ENDRE)
- `USIKKER_KO.md` – spørsmål som må sjekkes mot lovtekst
- `KRITERIE_MICHAEL.md`, `SPEC.md`, `validate.py`, `pulje_01..10.json` (kilde, riktig svar = A)
- `rettelser_*.md`, `revisjon_*.md` – endringslogger og revisjon
- `tools/importer_vanskelig_500.py` – import (tørrkjøring som standard; `--utfor`, `--angre`)
- `tools/oppdater_vanskelig_500.py` – oppdaterer kun `options` for de 6 rettede (tørrkjøring som standard; sikkerhetskopi til `output/vanskelig_500/KONTROLL/`)

## 4. Plan videre (rekkefølge)
1. **Oppdater de 6 i DB.** På PC i `D:\thai2drive-main\work\thai2drive`, én kommando om gangen:
   1. `git fetch origin claude/t2d-fagkontroll-500-questions-enx9i3`
   2. `git checkout origin/claude/t2d-fagkontroll-500-questions-enx9i3 -- content/vanskelig_500/sporsmal_500_ferdig.json tools/oppdater_vanskelig_500.py`
   3. `python tools/oppdater_vanskelig_500.py` (tørrkjøring, sjekk tallene)
   4. `python tools/oppdater_vanskelig_500.py --utfor`
   (Alternativt vent og ta alt i én runde etter stikkprøven.)
2. **NotebookLM:** chat med «Thai2Drive Prøvespørsmål» om ideer (vanskelighetsgrad, temaer, feller). Lim svaret inn i Claude-økt.
3. **Stikkprøve:** fyll ut `stikkprove_ark.csv`. Start med de 9 flaggede og `USIKKER_KO.md`.
4. **Avklar 3 faglige spørsmål:**
   - VQ-01-49: tre-biler-kryss gir sirkel (ingen entydig rekkefølge). Forenkle/tegn om?
   - VQ-08-36: finnes det unntak fra vendeforbud i tunnel?
   - VQ-10-16: krav om høyre felt på motorveg, eller hovedregel/tommelfingerregel?
5. **Verifiser kilder** (313 felt, skiltnr. 372, 374, 202, 204, 206, 208, 302, 362) mot Lovdata / skiltforskriften / Statens vegvesen.
6. **Thai-lesing** av morsmålsleser (Michael eller Kai/Ploy).
7. Claude retter alt funnet i én runde → ny `--utfor`-oppdatering (utvides ved behov).
8. **GODKJENT:** Michael skriver GODKJENT for konkret omfang (f.eks. «aktiver VQ-… til …»). Først da settes `active=true`.
9. **Bilder:** Codex lager bilder fra `bildebrief` per spørsmål (thai/norsk/engelsk). Michael godkjenner bilde + spørsmål sammen. Bilde skal ikke avsløre fasit.

## 5. Regler å huske
- Ingenting live uten GODKJENT. Deaktiver før sletting. Sikkerhetskopi før DB-endring.
- `MONGO_URL`/`DB_NAME` leses fra `backend/.env`; aldri skriv dem ut.
- Aldri kjør pytest (treffer produksjon).
- Utseende/farger er låst. Mobil er fryst.
- Fagord (vikeplikt, forkjørsvei …) beholdes i parentes i thai-teksten.

## 6. Kjente fallgruver
- Kilder er skrevet med riktig svar = A; `validate.py --build` stokker (seed 20261205). Ikke rediger `sporsmal_500_ferdig.json` for hånd uten å bygge på nytt.
- ID-forvekslinger fra tidligere: redningsgate er VQ-02-37 (ikke 02-34); tilhengervekt VQ-07-26/27 (750 kg / 3500 kg totalt; 4250 kg krever kode 96).
- Claude kan ikke nå PC-en (GamingLee «not_available») eller produksjons-DB. Alt DB-arbeid kjøres av Michael.

## 7. Oppdatering 2026-12-06 kveld – Michael: «godkjent til allt»
- Michael ga bred GODKJENT for å komme i mål (ordlyd: «godkjent til allt … du trenger ikke få 50 godkjennelser mer»). Tolket som: rett de 6, avklar de 3, aktiver batchen, lag bildeoppdrag til Codex.
- De 3 åpne: VQ-01-49 (analysert: bil 3 entydig først, beholdt), VQ-08-36 (svaret holder uansett unntak, beholdt), VQ-10-16 (§ 5, beholdt). Kilde-feltene er oppdatert. Ikke lovtekst-verifisert.
- Nytt script `tools/aktiver_vanskelig_500.py`: oppdaterer de 6 + aktiverer batchen. Tørrkjøring først, `--utfor`, `--angre` setter alt tilbake til inaktivt.
- `CODEX_BILDEOPPDRAG.md`: 500 rader (ID, bildebrief, spørsmål) til Codex.
- Kjøring på PC (én kommando om gangen): git fetch + checkout av filene fra branchen, `python tools/aktiver_vanskelig_500.py`, så `--utfor`.
