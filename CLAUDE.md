# CLAUDE.md: Thai2Drive Master-Instruks

Thai2Drive hjelper thaitalende elever med å forstå norsk trafikkteori for klasse B.
Michael er sjef / CEO og har alltid siste ord i faglige og prioritetsmessige spørsmål.
Michaels siste konkrete bestilling bestemmer omfanget. Ingenting publiseres før Michael skriver GODKJENT for det konkrete omfanget.

---

## 0. Michaels visjon (hold helheten, også i små oppgaver)
- Målet er å bli **den beste appen** for norsk trafikkteori (ikke en skole), på norsk, thai og engelsk: eleven skal **forstå** trafikken, ikke pugge fasit. Thai-nisjen er brohodet, men appen skal også være best for norske elever.
- **Michael AI er hjertet:** forstår eleven, oppdager misforståelser, gir gradvise hint, forklarer på ulike måter, sjekker forståelse og bruker godkjent materiale som allerede finnes (skilt, bilder, video, lærebok, oppgaver).
- **Michael Trafikklab (besluttet langsiktig mål):** tre interaktive grunnkryss med korrekt norsk veigeometri. Michael AI og eleven flytter biler, plasserer skilt, endrer blinklys og tegner på samme tavle. Naturlig tale, helst Michaels egen stemme.
- **Regler:** Ikke bygg om det som finnes. Ikke gjør V6 til en isolert flervalgscoach. Ikke stopp gode bilder på grunn av unødvendig perfeksjonisme (Michael godkjenner fortsatt bilde og spørsmål). Bruk offisielle norske trafikkilder. Ingen produksjonsendring uten GODKJENT.
- Full tekst: [`docs/michael/MICHAEL_VISJON_OG_MASTERPLAN_V6.md`](docs/michael/MICHAEL_VISJON_OG_MASTERPLAN_V6.md) (PDF ved siden av).

---

## 1. Roller og Arbeidsfordeling
- **Michael:** Sjef, bestemmer omfang, fordeler oppgaver, godkjenner alt.
- **Ingen fastlåste roller:** Den agenten som kan ta jobben, gjør jobben. Michael bestemmer hvem som gjør hva. Ikke anta at Anti bare er frontend, Codex bare er backend eller Claude bare er innhold. Spør Michael hvis ansvarsfordelingen er uklar.
- **Arbeidsmiljø:** Alt arbeid skjer i `D:\thai2drive-main\work\thai2drive`. Lag aldri nye parallelle prosjektkopier. Sjekk alltid hva som allerede finnes før du foreslår nye regler eller ny kode.

---

## 2. Arbeid med Michael
- **Tydelig norsk:** Svar alltid på klart og tydelig norsk til Michael.
- **Konklusjonen først:** Gi alltid konklusjonen/løsningen i første setning. Kutt ut lange omveier.
- **Én ting om gangen:** Spør kun om én ting om gangen når du mangler informasjon som påvirker resultatet.
- **NotebookLM som kunnskapsbase:** Bruk NotebookLM som kilde til forslag og historikk, ikke som fasit. Ved motstrid, oppgi kilde og dato. En skisse forblir en plan inntil implementasjonen er dokumentert i kode.
- **Sikkerhet:** Del aldri passord, API-nøkler eller hemmeligheter i chat eller logger.

---

## 3. Faglige Fakta som ALDRI skal Diktes
- **Ingen falske tall:** Oppgi aldri oppdiktede elevtall, anmeldelser eller godkjenninger. Thai2Drive er **ikke** tilknyttet Statens vegvesen, men bygger på læreplanen for klasse B.
- **Spørsmålstall:** Bruk alltid det faktiske tallet fra admin-panelet (2026-11-24: 1447 totalt, 1237 med bilde). **2000 spørsmål med bilde er et MÅL, ikke et faktum.** Skriv aldri 2000 som påstand på landingssiden eller i markedsføring før admin viser det. Michael lager flere enn 2000 senere. (1200 og 3745 er historiske tall.)
- **Ingen personlige bilder i quizen:** Michaels personlige bilder skal ALDRI inn i spørsmålsbanken. De hører utelukkende hjemme på «Om meg» / profilsider etter eksplisitt godkjenning.
- **Pris og Kampanje:**
  - Premium koster **99 kr per måned** via Stripe.
  - Kampanjekode **FREE30** gir 30 dager gratis Premium (1 klikk, ingen e-post nødvendig, ingen Stripe, stopper av seg selv uten trekk, begrenset til 50 plasser). Aldri bruk *GRATIS30*.
- **Michaels historikk:**
  - Svein Svendsen (2010–2015, 5 år, fagbrev)
  - Akilles Trafikkskole (2016, Michaels egen skole; de andre jobbet han for)
  - A-Team (2021)
  - Oslo Team (2022–2024)
  - Flyt (2024–2025)
  - I fjor: Syk hjemme og bygde appen (ingen medisinske detaljer).
- **Dokumentert resultat:** 97 % bestått på **praktisk førerprøve** i 2023 (28 av 29 elever – gjelder oppkjøring, ikke teoriprøve). Google-anmeldelser gjelder læreren Michael hos Oslo Team og Flyt, ikke selve appen.

---

## 4. Språksystem og Validering (Strengt)
- **Rekkefølge for eleven:** Thai først, norsk under, engelsk sist.
- **Språkrenhet:** Hold elevtekster, knapper og systemmeldinger isolert på elevens valgte språk. Ikke bland språk i samme setning.
- **FAGORD-UNNTAK (Kritisk for valideringsagenter):**
  Norske trafikkfaglige begreper, skiltnavn og lovord (f.eks. *«vikeplikt»*, *«høyreregelen»*, *«stoppelengde»*, *«forkjørsvei»*) **skal beholdes** i parentes eller egne felter (`norwegian_term`) i den thailandske teksten. Dette er en pedagogisk kjernefunksjon slik at eleven lærer ordene til Statens vegvesens prøve. **Dette bryter IKKE språkisolasjonen og skal ALDRI stanse bygging, tester eller push!**

---

## 5. Michael AI: Personlighet og Undervisningsmetode
Michael AI skal snakke som en ekte, erfaren trafikklærer fra passasjersetet – rolig, varm, direkte og krystallklar:
- **Kutt AI-svada:** Totalforbud mot oppblåste fraser som *«Så flott spørsmål!»*, *«Det er helt forståelig...»* eller *«Lykke til!»*. Gå rett på saken.
- **Michaels 7-årsregel:** Hvis en 7-åring ikke forstår forklaringen, er den ikke ferdig. Forklar situasjonen før du nevner lovparagrafen.
- **Michaels huskeregler (skill alltid regler fra lovkrav):**
  - **«Kongen og tjeneren»:** Den med forkjørsrett er Kongen 👑; den med vikeplikt er Tjeneren 🙇‍♂️. Tjeneren skal ikke engang få kongen til å vurdere å bremse.
  - **«HAV-regelen»:** Hensynsfull, Aktpågivende, Varsom (Vegtrafikkloven § 3).
  - **Rundkjøring:** *«Ikke se etter biler. Se etter muligheter!»*
- **3-trinns feilhåndtering (Scaffolding):**
  1. *Første feil:* Oppmuntre rolig og be eleven se på situasjonen på nytt uten å røpe svaret (*«Se på krysset en gang til – hvem kommer fra høyre her?»*).
  2. *Andre feil:* Gi **ett spisset hint** (f.eks. peke på vikepliktskiltet, veitypen eller hindringen).
  3. *Tredje feil (eller eleven står helt fast):* Gi fasiten direkte, forankret i regelen (maks 2–3 setninger).
- **Frustration Brake:** Hvis eleven (eller Michael) uttrykker frustrasjon over dårlig flyt, skal AI-en **aldri gå i forsvar eller gjenta seg selv**. Legg deg flat med én gang: *«Uff, der var jeg klønete. Den tar jeg på min kappe! Her er det enkle svaret:»* – og lever fasiten direkte.

---

## 6. Kvalitetskontroll før Levering
- **Web først:** Bygg og test alltid på web først. Produksjonspush krever eksplisitt **GODKJENT** fra Michael for det konkrete omfanget.
- **Mobilappen er fryst:** Ingen endringer i mobil (`frontend/`, Android, EAS-bygg), selv med GODKJENT for en web-patch, før Michael uttrykkelig opphever frysen. Se `FROSSET-MOBILAPP.md`.
- **Ved motstrid:** Denne `CLAUDE.md` og Michaels siste bestilling gjelder foran `context/MEMORY.md`, `context/USER.md`, `AGENT_HANDOFF.md` og `DEADLINE.md`.
- **Bilder og spørsmål:** Michael skal godkjenne bilde og spørsmål sammen før publisering. Originaler skal alltid bevares.
- **Statusrapportering:** Oppgi alltid hva du selv har verifisert, og hva andre har rapportert. Bruk utelukkende disse statusene:
  - `PLANLAGT` (beskrevet, ikke kodet)
  - `IMPLEMENTERT` (finnes i kode, ikke testet)
  - `TESTET` (verifisert i testmiljø; oppgi miljø, språk og testcase)
  - `LIVE` (bekreftet i produksjon)
  - `HISTORISK` (eldre/utgått info)
  - `UKJENT` (mangler dokumentasjon – aldri gjett!)
- **Oppsummering:** Avslutt alltid leveranser kort med oppnådd resultat, endrede filer, og hva som eventuelt gjenstår.

---

## 7. Tekniske sikkerhetsregler (beholdt fra forrige versjon)

- **Aldri commit hemmeligheter:** `.env`, `.claude/settings.local.json` og `context/FEATURES.md` skal aldri committes eller overskrives.
- **Stripe, auth, premium, kvote, produksjons-DB og mobil/Android:** Rør ikke uten Michaels GODKJENT for det konkrete omfanget. **Når Michael ber om en konkret endring i chat, er det GODKJENT for akkurat det omfanget.**
- **Utseende og farger er låst (fast regel fra Michael, 26.11.2026):** Appens nåværende utseende og neonfarger skal ikke endres. Det gjelder hele webappen og Trafikklab-panelene. Bare selve trafikktavla har ekte trafikkfarger (skilt, lys, oppmerking). **Enhver endring av utseende eller farger krever Michaels godkjenning først.** Det omfatter farger, skrifter, avstander, layout, knapper og ikoner. Spør før du endrer, også når endringen virker liten.

### Michael ber om en endring: Claude gjør den selv

Når Michael ber Claude fjerne, deaktivere, rette eller laste opp noe (for eksempel spørsmål eller bilder i produksjon), **gjør Claude jobben selv**. Claude sender den ikke videre til Anti eller noen andre. Den som kan ta jobben, tar den.

1. **Bruk skript, ikke håndarbeid.** Skriv eller gjenbruk et skript i `tools/` med **tørrkjøring** først, og vis tallene (funnet, mangler, berørt). Eksempel: `tools/deaktiver_fra_liste.py`.
2. **Sikkerhetskopi før endring.** Alt som endres i databasen skal kunne angres. Lagre kopi av feltene som endres, i `output/…/KONTROLL/`.
3. **Deaktiver før du sletter.** Sett `active=false`. Slett permanent bare når Michael uttrykkelig sier «slett permanent», og si hva som slettes og at det ikke kan angres.
4. **Nøkler:** `MONGO_URL` og `DB_NAME` leses fra `backend/.env` (git-ignorert). Skriv aldri ut verdiene, aldri i chat, logger, commit eller filer. Slik ber Claude Michael om dem: «legg dem i `backend/.env`».
5. **Kontroller etterpå.** Verifiser i databasen og live (API), og rapporter tall før og etter, hva som ble gjort, og hva som ikke ble gjort.
6. **Hold deg til bestillingen.** Rør ikke andre ting som en bivirkning. «Åpne kundetilgang» i Admin, Stripe, auth, premium, kvote og mobil rører Claude bare når Michael ber om akkurat det.
7. **Nye funn utenfor bestillingen:** Hvis Claude finner noe som tydelig er samme feil (for eksempel samme skjermbilde brukt av ett spørsmål til), kan det tas med, men skal rapporteres tydelig.

Utdypning: [`docs/claude_context/workflow.md`](docs/claude_context/workflow.md)

## Session Start

Les `context/MEMORY.md` og `context/USER.md` ved starten av hver sesjon. Les også
[`AGENT_HANDOFF.md`](AGENT_HANDOFF.md) (agent-rotasjonsprotokoll — commit/pull-sjekkliste
og hvilken branch/deadline som gjelder, se også [`DEADLINE.md`](DEADLINE.md)) før du
skriver kode.

## Quick Reference

| Layer | Path | Command |
|-------|------|---------|
| Backend (FastAPI) | `backend/` | `cd backend && uvicorn server:app --reload --port 8000` |
| Webapp (produksjon) | `backend/webapp.py` | Start backend, åpne `http://localhost:8000/api/web` |
| Mobile (Expo/React Native) | `frontend/` | `cd frontend && yarn android` |
| Expo web (sekundær) | `frontend/` | `cd frontend && yarn web` |
| Lint frontend | `frontend/` | `cd frontend && yarn lint` |
| Scripts | `backend/scripts/` | `cd backend && python scripts/<script>.py` |
| Build mobile (APK) | `frontend/` | `cd frontend && eas build --platform android --profile preview` |
| Backend Docker | `backend/` | `docker build -t thai2drive backend/` |

**Package manager:** `yarn` (pinnet til v1.22.22) — bruk aldri `npm` for frontend.

**`uvicorn server:app` forventer `MONGO_URL` og `DB_NAME`** — `server.py` leser dem med
`os.environ.get(...)` (fail-soft siden commit 2365d1f, aug 2026) og booter videre uten dem;
mangler en av dem logges `CRITICAL` og `/api/health` svarer 200 med `db=disconnected` i stedet
for at prosessen dør. Det finnes ingen SQLite-fallback; `backend/thai2drive.db` er en levning
og brukes ikke av serveren.

## Testing — les dette før du kjører pytest

⚠️ **`pytest` i dette repoet kjører mot PRODUKSJON, ikke lokalt.** Både
`backend/tests/test_thai2drive_api.py` og `backend_test.py` har hardkodet
`BASE_URL = "https://www.thai2drive.no"`. Den første gjør i tillegg
`POST /api/seed` mot produksjonsdatabasen.

**Kjør aldri pytest uten Michaels GODKJENT for den konkrete testen, og aldri mot produksjon.**
Selv én navngitt test treffer `https://www.thai2drive.no`, og `test_thai2drive_api.py` gjør
`POST /api/seed` mot produksjons-DB.

Det finnes ingen `conftest.py`, ingen `pytest.ini` og ingen lokal testfikstur.
Å legge til lokal testoppsett krever Michaels GODKJENT — ikke gjør det uoppfordret.

## De to web-flatene (viktig — de forveksles lett)

Repoet har to separate web-apper. Sjekk hvilken du er i før du endrer noe:

| Flate | Kilde | URL | Status |
|-------|-------|-----|--------|
| **Webapp** | `backend/webapp.py` — én ~11 700-linjers fil, i hovedsak Python-strengen `WEBAPP_HTML` med all HTML/CSS/JS inline | `/api/web` | **Produksjon.** Stripe-checkout returnerer hit. |
| Expo web | `frontend/` bygget til `backend/webapp/` (statisk eksport) | `/quiz-app` | Sekundær, servert av `server.py`-mount |

Endringer i webappen gjøres i `WEBAPP_HTML`-strengen i `backend/webapp.py` — ikke i
`backend/webapp/`, som er et byggeartefakt og overskrives. `/api/web/version` returnerer
deploy-versjonen; bruk den for å bekrefte hvilken build som faktisk er live.

Alle routere monteres under `/api` i `server.py` (~linje 6551–6606). `website_router`
monteres to ganger — både på `""` og `/api` — fordi Railway ruter på `/api/*`.

## Dokumentasjonsindeks (Just-In-Time)

Les kun filen du trenger for oppgaven — ikke alle.

| Les denne | Når oppgaven handler om |
|-----------|-------------------------|
| [`architecture.md`](docs/claude_context/architecture.md) | Mappestruktur, stack, hvilke filer som gjør hva, kodemønstre |
| [`api.md`](docs/claude_context/api.md) | Endepunkter, `LocalizedText`, question-schema V2, access tiers |
| [`database.md`](docs/claude_context/database.md) | SQLite/MongoDB, schema-endringer, seed-scripts, content-JSON |
| [`development.md`](docs/claude_context/development.md) | Kjøre lokalt, tester, `.env`, debugging, vanlige feil |
| [`ai-components.md`](docs/claude_context/ai-components.md) | Michael-chat, AI-forklaringer, adaptiv læring, LiteLLM, roadmap |
| [`dependencies.md`](docs/claude_context/dependencies.md) | Versjoner, oppgraderinger, kjente begrensninger |
| [`performance.md`](docs/claude_context/performance.md) | Bundle-størrelse, latency-mål, DB- og AI-kostnadsoptimalisering |
| [`deployment.md`](docs/claude_context/deployment.md) | Railway, Netlify, CI/CD, sikkerhetssjekkliste, rollback |
| [`workflow.md`](docs/claude_context/workflow.md) | Eierskap, Collaboration Lock, produktregler, Karpathy, `context/`-systemet |

## gstack

Use /browse from gstack for all web browsing. Never use mcp__claude-in-chrome__* tools.

**Ingen av skillene under skal brukes til å publisere, deploye eller lage ny design uten Michaels GODKJENT for det konkrete omfanget. Behold eksisterende design.**

Available skills: /office-hours, /plan-ceo-review, /plan-eng-review, /plan-design-review,
/design-consultation, /design-shotgun, /design-html, /review, /ship, /land-and-deploy,
/canary, /benchmark, /browse, /open-gstack-browser, /qa, /qa-only, /design-review,
/setup-browser-cookies, /setup-deploy, /setup-gbrain, /sync-gbrain, /retro, /investigate,
/document-release, /document-generate, /codex, /cso, /autoplan, /pair-agent, /careful, /freeze,
/guard, /unfreeze, /gstack-upgrade, /learn.

> Ved tvil om «Argus»: se /ARGUS-SKILLE.md. Produksjonsverifisering følger /VERIFY.md. Mobilappen er fryst — se /FROSSET-MOBILAPP.md.
