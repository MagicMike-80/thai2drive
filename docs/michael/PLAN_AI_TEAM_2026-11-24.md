# Thai2Drive – Plan og AI-team

Utkast 2026-11-24. Michael godkjenner og har siste ord. Tidsanslag er anslag, ikke løfter. Alt markert PLANLAGT er ikke bygget. Ingenting publiseres før Michael skriver GODKJENT for det konkrete omfanget.

## Målet

Gjøre Thai2Drive til den beste appen for trafikkteori i Norge (en app, ikke en skole): først for thaitalende elever, og også for norske. Kjernen er Michael AI som forstår eleven, ikke en vanlig quiz.

## Nr 1 akkurat nå

**Nr 1 er bildesprinten: 1237 til 2000 spørsmål med bilde.** Det er det du allerede jobber med, og det er det som gir mest synlig verdi raskest.

Parallelt må **Anti og Codex rydde i repoet** (spor B), fordi parallelt arbeid ellers kolliderer:
- 118 filer er ucommittet.
- Arbeidsbranchen er 7 commits bak `origin/main`.
- V6-koden ligger på en separat testbranch.

## Prioritert rekkefølge

| # | Hva | Hvorfor | Anslått tid |
|---|---|---|---|
| 1 | Bildesprint mot 2000 med bilde | Mest synlig verdi, allerede i gang | 1–4 dager, avhengig av din godkjenningstid |
| 2 | Repo-opprydding (branch, ucommittede filer, V6-branch) | Uten dette kolliderer alt annet arbeid | 0,5–1 dag |
| 3 | Feilhåndtering i quizen: ikke fasit ved første feil, riktig forsøksteller | Hele Michael-metoden ligger ubrukt | 2–3 dager |
| 4 | Fart: `.dockerignore`, gzip, webp-bilder | Første inntrykk, særlig på mobil | 2–3 dager |
| 5 | Tillit og språk: rett «2000» til det som er live, fiks fagordmodalen, sperre mot personlige bilder | Ingen falske tall, språkrenhet | 1–2 dager |
| 6 | Mål FREE30 og start epost-sekvens på thai | Du vet ikke hva tallene er i dag | 1 uke for oppsett, deretter løpende |
| 7 | V6-pilot: samle branchene, din personlige test, kontrollert pilot | Michael AI som naturlig lærer | 2–3 uker |
| 8 | Elevopplevelse: statistikk, spaced repetition, opplesing | Gjør at elever kommer tilbake | 3–6 uker |
| 9 | Michael Trafikklab (tavle koblet til Michael AI) | Din viktigste langsiktige visjon | 3–5 måneder |
| 10 | Tale med Michaels egen stemme | Etter at samtalen fungerer | Etter V6 |

Alt etter punkt 6 forutsetter at punkt 1–5 er ferdig. Mobilappen er fryst og røres ikke før du opphever frysen.

## AI-teamet: hvem gjør hva (forslag)

Michael bestemmer hver gang. Reglene i `CLAUDE.md` sier at ingen roller er fastlåst, så dette er en start.

| Rolle | Foreslått ansvar | Kan ikke gjøre alene |
|---|---|---|
| **Michael** | Produkteier. Godkjenner hvert bilde og spørsmål sammen. Skriver GODKJENT per omfang | – |
| **ChatGPT** | Koordinering, prioritering, bildegenerering, bilde- og spørsmålsforslag | Kan ikke se filene dine uten opplasting |
| **Claude (meg)** | Plan, kodegjennomgang, pedagogisk kontroll, språkrenhet, forslag til patcher i quiz og Michael-svar | Rører ikke Stripe, auth, produksjons-DB eller mobil uten GODKJENT |
| **Codex** | Kode, integrasjon, sikkerhet, testing. Repo-opprydding og fart | – |
| **Anti** | Backend, database og deploy, inkludert opplasting av bilder til GridFS | – |
| **Argus** | Uavhengig sluttkontroll i produksjon etter `VERIFY.md` | Ingen skrivetilgang til kode |
| **Kai / Ploy** | Testelever (norsk og thai) som tester Michael AI | Ikke fagkilde |
| **Gemini / NotebookLM** | Kildebasert forskning og offisielle trafikkregler | Kilde, ikke fasit |

## Hvem tar hvilket punkt

| # | Eier | Støtte | Kontroll |
|---|---|---|---|
| 1 Bildesprint | Michael (godkjenner) + ChatGPT (lager) | Anti (laster opp), Claude (kontrollerer spørsmålstekst og språk) | Argus |
| 2 Repo-opprydding | Codex | Anti | Claude |
| 3 Feilhåndtering | Claude (patch i `webapp.py`) | Codex (testing) | Argus + Michaels test |
| 4 Fart | Codex | Anti (deploy) | Argus |
| 5 Tillit og språk | Claude | Codex (sperre mot personlige bilder) | Argus |
| 6 FREE30-måling og epost | Anti (data) | Claude (thai-tekster), Ploy | Michael |
| 7 V6-pilot | Codex | Claude (pedagogikk), Kai og Ploy (test) | Michael + Argus |
| 8 Elevopplevelse | Codex | Claude | Argus |
| 9 Trafikklab | Avklares av Michael | – | – |

## Arbeidsregler for hele teamet

1. **Én eier per filområde.** To agenter endrer ikke samme fil samtidig. `backend/webapp.py` og `backend/server.py` har én eier om gangen.
2. **Én branch per spor**, laget fra oppdatert `main`. Ingen blanding av urelaterte endringer i samme commit.
3. **Statusord kun:** PLANLAGT, IMPLEMENTERT, TESTET, LIVE, HISTORISK, UKJENT. Hver rapport sier hva avsenderen selv har verifisert.
4. **Ingen rapport er sann bare fordi en annen agent sier det.** Argus avgjør LIVE.
5. **Godkjenning før publisering:** Michael skriver GODKJENT for det konkrete omfanget før noe går til produksjon. Det gjelder også bilder.
6. **Pytest kjører mot produksjon** i dette repoet. Ingen kjører den uten GODKJENT for den konkrete testen.
7. **Daglig statuslinje** fra hver eier: gjort, ferdig-testet, blokkert, trenger Michael.

## Tidslinje (anslag)

| Når | Hva skjer |
|---|---|
| **Dag 1** | Bildesprint i gang. Codex rydder repoet. Claude patcher feilhåndtering og språkfeil (på egen branch) |
| **Dag 2–4** | Fortsett bilder. Fart (gzip, webp, `.dockerignore`) ferdig og deployet etter GODKJENT |
| **Uke 1** | Punkt 1–5 ferdig, Argus kontrollerer i produksjon. CLAUDE.md og landingssiden viser det faktiske tallet |
| **Uke 2** | FREE30 måles, første thai epost-utsendinger. V6-branchen samles og testes lokalt |
| **Uke 3–4** | Din personlige V6-test på norsk og thai. Kontrollert pilot med én testkonto |
| **Uke 4–8** | Statistikk, spaced repetition og opplesing. Åpning for flere elever når pilot er godkjent |
| **Måned 3–6** | Trafikklab, bygget i steg: ett kryss, deretter Michael AI-kobling |

Tidene forutsetter at dere jobber parallelt og at du bruker 1–2 timer om dagen på godkjenning. Hvis godkjenning går tregere, forskyves alt.

## Det som er uklart og må avklares

1. **Hvor ligger V6 i dag, og hvem eier branchen?** Uavklart.
2. **Hvor er de ca. 400 bildene og de 200 tidlige oppgavene?** De er ikke funnet som én liste.
3. **Er 2000 totalt eller 2000 med bilde?** Du svarte med bilde. 2000 med bilde krever minst 553 helt nye spørsmål.
4. **Hva er riktig 3- og 12-månedspris** (249 og 699 kr finnes i koden)? Bekreft at de er ønsket.
5. **Beståttgaranti, bildelisens fra Statens vegvesen og telefon/bosted/fingerprint i FREE30** er forretnings- og personvernbeslutninger. De er ikke planlagt før du bestemmer.

## Neste konkrete steg (forslag)

1. Michael skriver GODKJENT for repo-opprydding (Codex) og for patch av feilhåndtering og språkfeil (Claude).
2. Michael peker på mappen med de 200 tidlige oppgavene.
3. Claude kjører read-only telling av hvilke bilder i de fire mappene som allerede er i databasen.
