# Godkjenningslogg (Michael)

Her står det hva Michael har godkjent, når, og hvor det ligger. Nyeste øverst.

## 2026-11-29 – Restfeil fra Michaels thai-samtale

- **Godkjent av:** Michael skrev «GODKJENT, gå live» i chat 29.11.2026.
- **Omfang:** Frustrasjonsbremsen fjerner thai-spørsmål uten «?» på slutten, kjenner igjen «สอนยาก» og svarer på lærerens eget forrige spørsmål. พี่-vakta følger elevens ønske (f.eks. น้อง). Faste thai-tekster bruker พี่ i stedet for คุณ. Skyld ved kollisjon sies aldri bastant (vegtrafikkloven § 3).
- **Commit:** fbceb51 på main. **LIVE:** `/api/web/version` = 2026-11-29-fbceb51a, og `/api/teacher/chat` svarte med `build_commit` fbceb51: TH frustrert uten spørsmål på slutten, TH «kall meg น้อง» fulgt i to svar, NO skyld uten «hans feil».
- **Angre:** `git revert fbceb51` og push til main.

## 2026-11-29 – Restfeil etter stemmebanken

- **Godkjent av:** Michael skrev «GODKJENT, gå live» i chat 29.11.2026.
- **Omfang:** Frustrasjonsbremsen kjenner igjen «du forklarer dårlig» (NO/TH/EN) og avslutter uten spørsmål. Emoji fjernes. Thai bruker พี่ i stedet for คุณ. Mellomrom etter norsk fagord på nivå 2, og ingen «venstresving»-ordlistelinje ved «venstre ut av rundkjøringen». Paragrafretting i stemmebank-dokumentet (høyreregelen = § 7 nr. 2).
- **Commit:** 310549f + dcbada3 på main. **LIVE:** `/api/web/version` = 2026-11-29-dcbada3b, og `/api/teacher/chat` svarte med `build_commit` dcbada3 på NO, TH nivå 2 (to tilfeller) og EN: ingen emoji, ingen คุณ, frustrasjonssvar uten avsluttende spørsmål.
- **Angre:** `git revert dcbada3` og push til main.

## 2026-11-29 – Stemmebanken: de fem siste replikkene

- **Godkjent av:** Michael skrev «GODKJENT, gå live» i chat 29.11.2026.
- **Omfang:** Tredje feil, riktig svar, «jeg kom først», «venstre ut av rundkjøringen» og «hvor lang tid før prøven» er lagt til i `_MICHAEL_VOICE_BANK` (NO/TH/EN). Michael AI sier regelen før humoren, «blink feil» er tatt ut, og fetterhistorien fortelles i tredje person.
- **Commit:** 51c6bfb på main. **LIVE:** `/api/web/version` = 2026-11-29-51c6bfb5, og `/api/teacher/chat` svarte med `build_commit` 51c6bfb på NO og TH.
- **Angre:** `git revert 51c6bfb` og push til main.

## 2026-11-29 – Michaels stemmebank i Michael AI

- **Godkjent av:** Michael skrev «GODKJENT, gå live» i chat 29.11.2026.
- **Omfang:** `_MICHAEL_VOICE_BANK` i `backend/teacher_chat.py`. Michaels egne replikker er toneeksempler på NO, TH og EN. Faglige rettinger er gjort (skilt på egen side, «blink feil», grønt lys, HAV «unødig»).
- **Commit:** 5d29da2 på main. **LIVE:** `/api/web/version` = 2026-11-29-5d29da23, og `/api/teacher/chat` svarte med `build_commit` 5d29da2 på NO og TH.
- **Kilde:** `docs/michael/MICHAEL_STEMMEBANK_20_SITUASJONER.md` + PDF, test i `TEST_STEMMEBANK_LOKAL_2026-11-28.md`.
- **Angre:** `git revert 5d29da2` og push til main.
- **Gjenstår:** 5 situasjoner mangler Michaels ord.

## 2026-11-28 – Faktakontroll I og J (NotebookLM «Thai2Drive Prøvespørsmål»)

- **Resultat:** I-001..I-020 og J-001..J-014 RIKTIG, med to unntak: **I-014 FEIL** (påkjøringsfelt: svaret «du har vikeplikt» er ikke støttet; regelen er gjensidig samhandling, trafikkreglene § 8 nr. 3) og **I-006 PRESISER** (stoppskilt: ok, vikeplikt for kryssende trafikk i begge retninger).
- **I-014 er IKKE importert** (mangler bilde, og spørsmålet må skrives om). J-014 var ikke ferdig lest.
- Flere svar er merket «praksistips, ikke fra kilde» (I-007, I-008, I-012, J-006): faglig riktige, men ikke ordrett i kildene.
- **I-001..I-020 importert i dag som skjulte utkast (unntatt de uten bilde) er dermed fagkontrollert, men Michael har ikke aktivert dem.**

## 2026-11-28 20:15 – snudd-bilde-20261128

- **Godkjent av:** Michael: stikkprøve godkjent i chat 28.11.2026
- **Omfang:** 32 spørsmål med bilde, importert som skjulte utkast (active=false). Michael aktiverer selv i Admin.
- **IDer:** G-001, G-002, G-003, G-004, G-005, G-006, G-007, G-008, H-001, H-002, H-003, H-004, H-005, H-006, H-007, H-008, H-009, I-001, I-002, I-003, I-004, I-005, I-006, I-007, I-008, I-009, I-010, I-011, I-015, I-016, I-020, S-001
- **Full liste (spørsmål-ID, bildefil, SHA-256):** `output/quizbilder-fagkontroll-20261121/KONTROLL/godkjenningslogg-snudd-bilde-20261128.csv`
- **Angre:** `--angre` med backup-filen i samme KONTROLL-mappe (`backup-godkjente-*.json`).
- **Ikke kontrollert på importtidspunktet:** fakta for I-serien i Prøvespørsmål.
- **Venter:** Argus-pakke (produksjonsverifisering etter VERIFY.md) når spørsmålene er aktivert og live.

