# Test: Michaels stemmebank i Michael AI, lokalt mot ekte modell

Status: TESTET lokalt 2026-11-28 (Windows, Python 3.12). Testen brukte en falsk database i minnet og ekte LLM-kall. Det ble ikke gjort kall mot produksjons-DB eller thai2drive.no, og pytest ble ikke kjørt.
Kode: `_MICHAEL_VOICE_BANK` i `backend/teacher_chat.py`, lagt til etter `_MICHAEL_SIGNATURE_TOUCHES` i systemprompten. Bare blokken for valgt språk sendes med.

| # | Språk/nivå | Elev | Resultat |
|---|------------|------|----------|
| 1 | NO | nervøs før prøven | «Litt nerver er faktisk bra – det skjerper fokuset». Fikk et rolig repetisjonsråd. Litt langt. |
| 2 | NO | «jeg gir opp» | Frisørhistorien kom i tredje person («Michael var frisør …»). |
| 3 | NO | «JEG BESTO!!» | «Se der ja! Nå snakker vi!» Spør om det gjaldt teori eller oppkjøring. |
| 4 | NO | grønt lys | Faglig riktig og uten skyld-påstand: «det er du bak rattet som må se dem og stoppe». |
| 5 | NO | «du forklarer dårlig» | Brukte Michaels ord: «Det er min feil, vi tar det igjen! … en 10-åring». Forklarte enkelt. |
| 6 | TH 1 | nervøs | Ren thai, พี่ + ครับ. «ตื่นเต้นเป็นเรื่องปกติ … ช่วยให้มีสมาธิ». |
| 7 | TH 1 | vil gi opp | Frisørhistorien i tredje person («ไมเคิลเองก็เป็นช่างตัดผม»), «เดี๋ยวก็เป็นเอง». |
| 8 | TH 1 | bestått | «ยินดีด้วยมากๆ ครับพี่ สุดยอดไปเลย!», men med en 🎉 |
| 9 | TH 1 | grønt lys | Riktig, ingen påstand om at loven alltid beskytter fotgjengere. |
| 10 | TH 2 | frustrert | Sa unnskyld, forklarte vikeplikt enkelt, med «การให้ทาง (vikeplikt)». |
| 11 | TH 2 | «bare gi svaret» | Ga svaret direkte (høyreregelen). Michaels «ingenting kommer gratis» ble ikke brukt. |
| 12 | EN | vil gi opp | Michaels linje og frisørhistorien i tredje person. |
| 13 | EN | blinklys | Riktig budskap, men viste til «Trafikkreglene § 7» for feltskifte. Paragrafen er ikke kontrollert. |

## Restfunn (ikke nye feil fra denne endringen)

- Svar 5 og 10 ender med et kontrollspørsmål, selv om CLAUDE.md sier at frustrasjonsbremsen skal levere svaret uten spørsmål.
- Svar 8 har emoji, selv om reglene forbyr det.
- Svar 11: direkte forespørsler sendes til eksisterende kode for direkte svar. Derfor brukes ikke snarvei-replikken når eleven ber om fasit.
- Svar 13: paragrafhenvisningen må sjekkes mot Lovdata.
- Mellomrom mangler før thai-tekst etter norsk fagord i parentes («(vikeplikt)คือ»).

## Runde 2 (2026-11-29): de fem siste situasjonene

Oppsettet er det samme som i runde 1.

- **NO «jeg kom først»:** «At du kom først til krysset gir deg ingen forkjørsrett – det er skilt, lys og høyreregelen som avgjør». Regelen kommer først, som det skal.
- **NO «hvor lang tid»:** Lover ingen dager. Forteller historien om Michaels fetter i tredje person, og bruker «passe nervøs, ikke blackout».
- **NO «venstre ut»:** «i Norge kjører du alltid ut til høyre … en vane fra venstrekjøring i Thailand».
- **TH 1 «kom først»:** ไม่ใช่ครับพี่ … การมาถึงก่อนไม่ได้ให้สิทธิ์อะไรเลย. Riktig.
- **TH 1 «hvor lang tid»:** Ingen dager, «ตื่นเต้นพอดีๆ ไม่ใช่ตื่นเต้นจนสมองว่าง». Ingen latinske bokstaver.
- **TH 2 «venstre ut»:** Riktig regel. To restfunn:
  - Første setning bruker «คุณ» i stedet for «พี่».
  - Den gamle ordlistelinjen gir «เลี้ยวซ้าย (venstresving)», som ikke passer og kommer fra `_ensure_level2_norwegian_term`.
- **EN «how long»:** Fetterhistorien i tredje person og et konkret første steg.

## Runde 3 (2026-11-29): restfeilene rettet

Kode i `backend/teacher_chat.py`:
- `_FRUSTRATION_TERMS` kjenner nå igjen klager på forklaringen, som «forklarer dårlig», «you explain badly» og «อธิบายยาก».
- `_drop_trailing_question` fjerner et avsluttende spørsmål når eleven er frustrert.
- `_strip_emoji` fjerner emoji fra alle svar.
- `_thai_address_as_phi` bytter pronomenet «คุณ» til «พี่». Ord som ขอบคุณ, คุณภาพ og คุณแม่ blir ikke rørt.
- `_ensure_level2_norwegian_term` setter mellomrom etter et innsatt fagord, og legger ikke til ordlistelinjen «venstresving».

Lokal test med ekte modell og falsk database:
- **NO, frustrert:** «Det er min feil, vi tar det igjen!», så en enkel forklaring. Svaret avslutter uten spørsmål.
- **TH 2, frustrert:** sier unnskyld og bruker พี่ hele veien. Fagordet kommer med mellomrom: «การให้ทาง (vikeplikt) แปลง่ายๆ». Svaret avslutter uten spørsmål.
- **TH 2, «venstre ut»:** «ในนอร์เวย์เราออกจากวงเวียนไปทางขวาเสมอ», uten คุณ og uten ordlistelinje.
- **TH 1, bestått:** ingen emoji.
- **EN, frustrert:** «that's on me», så en enkel forklaring. Svaret avslutter uten spørsmål.

## Runde 4 (2026-11-29): restfeil fra Michaels thai-samtale

Lokal test (ekte modell, falsk database), flere meldinger i samme økt:
- TH2 «ครูสอนยากมาก…»: «ความผิดผมเองครับพี่ …» og forklaring av vikeplikt. Svaret slutter uten spørsmål eller emnevalg.
- TH2 «ไม่ต้องเรียกผมว่าพี่ เรียกผมน้อง»: Michael AI bytter til น้อง og beholder det i neste svar. Vakta for พี่ slår seg av.
- TH2 og NO «kolliderer med bil fra venstre, hvem har skylden?»: forteller hvem som har vikeplikt, at skyld avgjøres sak for sak, og at vegtrafikkloven § 3 gjelder. Ikke lenger «nei, det er hans feil».
- Faste thai-tekster (velkomst, emnespørsmål, faktasvar) bruker nå พี่, ikke คุณ.
