# Trust & Truth – fase 0A/0B (2026-12-02)

Status: **IMPLEMENTERT LOKALT – IKKE TESTET I PRODUKSJON – IKKE PUBLISERT**

Branch: `fix/trust-and-truth-2026-12`

## Formål

Fjerne udokumenterte påstander fra den offentlige nettsiden, gjøre juridiske
sider og support riktige for web/Stripe/AI, og lukke de enkleste
sikkerhetshullene før videre vekstarbeid.

## Endret

### 1. Markedsføring og påstander

- `backend/landing.py`
  - «2 000 spørsmål med bilder» er erstattet med «Over 1 200 spørsmål med bilde» (og tilsvarende på thai/engelsk). Totaltallet 2 000 nevnes ikke lenger, siden 2 000 er et mål, ikke et faktum (CLAUDE.md §3).
  - «Online nå» er fjernet.
  - «10 SEC VIDEO PLACEHOLDER» og «video kommer snart» er fjernet; video-knappen peker nå til den ekte videoseksjonen, og `#videos`-ankeret finnes.
  - Google-vurderingen er tydelig merket som lærerens vurdering, ikke appens.
  - Eksamensomtalen sier «45 spørsmål · 90 min · krever Premium» og «ikke tilknyttet Statens vegvesen».
  - «Lær hvor som helst» er endret til «Lær i nettleseren» fordi offline ikke er støttet.
  - «Alle svar»/«every answer» er dempet til «svar» fordi et utvalg mangler forklaring.
  - «Oversatt og verifisert av morsmålstalere» er endret til «Oversatt til thai» fordi faglig thai-kontroll fortsatt er åpen.
  - «Ekte bilder fra norske veier» er endret til «norske trafikkmotiver».
  - Copyright er oppdatert til 2026.
  - Anmeldelsesveggen viser ikke lenger oppdiktede tall: «👍 2»–«👍 12» og relative datoer
    som «1 måned siden» er fjernet. Anmeldelsene er ekte (skjermbilder 2020–2025), men tallene
    og datoene fantes ikke. «VERIFISERT» og «Se Google-opptak» står igjen som beviset.

- `backend/i18n_routing.py`
  - Meta-beskrivelsene (th/no/en) i `i18n_routing.py` sier «over 1 200 spørsmål med bilde», ikke 2 000.
  - Engelsk tittel/beskrivelse er rettet fra «in Thai» til «for Thai speakers».
  - App-beskrivelsene bruker 1 200+ spørsmål med bilde.

### 2. Juss, personvern og support

- `backend/website.py`
  - `LAST_UPDATED` er satt til 2. desember 2026.
  - Personvern nevner nå web + app, Stripe, Segment, Railway, AI- og taleleverandører.
  - Personvern har nytt avsnitt om AI-samtaler, TTS og informasjonskapsler/lokallagring.
  - Personvern nevner Datatilsynet som klageinstans.
  - Vilkårene forklarer web/Stripe, app/butikk, oppsigelse, refusjon, angrerett og livstid.
  - Support forklarer web (Stripe) og app (Google Play/App Store) separat.
  - Support viser org.nr./adresse hvis `ORG_NUMBER`/`ORG_ADDRESS` er satt i miljøet.
  - Personvern sa «Ingen bilder eller kamera», men `/api/documents/upload` er live og kalles
    fra webappen. Nytt punkt 2e beskriver opplasting: filen leses i minnet, lagres ikke, og
    teksten sendes til AI-leverandøren.
  - `SUPPORT_EMAIL` kan settes i miljøet; Gmail er bare fallback for lokal/dev.
  - `/no|th|en/privacy`, `/terms` og `/support` svarer 301 til de norske sidene i stedet for 404.

### 3. Sikkerhet

- `backend/server.py`
  - `JWT_SECRET` har ikke lenger en offentlig fallback i produksjon. Uten `JWT_SECRET` nekter serveren å starte når Railway/`ENV=production` er satt.
  - Ny `SecurityHeadersMiddleware`: HSTS, X-Content-Type-Options, Referrer-Policy, X-Frame-Options, Permissions-Policy og CSP report-only.
  - Ny `RateLimitMiddleware`: enkle per-IP grenser for login, signup, passordreset, kampanje, AI-chat, TTS og dokumentopplasting (20/min). `/api/documents/upload`, `/api/documents/analyze` og `/api/documents/analyze-text` hadde ingen grense fra før.
  - `/api/questions/debug` er fjernet og erstattet av `/api/questions/stats`, som bare returnerer totalt antall og antall med bilde.
  - Nye Segment-hendelser: `Exam Started`, `Checkout Started`, `Purchase Completed`.

### 4. Tester

- `backend/tests/test_landing_copy.py` er lagt til. Den er en ren enhetstest uten nettverk, MongoDB eller produksjonskall.
- Ikke kjørt med pytest, fordi prosjektregelen krever Michaels GODKJENT for pytest. De samme assertionene er kjørt direkte i Python under arbeidet.

## Verifisert lokalt

Kjørt med `samarbeid/tools/verify_phase0.py` mot filsettet på `origin/main` (8ae8b4b):
**47 sjekker passert, 0 feilet, 2 advarsler.** Gate-en leser, parser og rendrer – den rører
ikke MongoDB, Stripe eller Segment, og kjører ikke pytest.

- `ast.parse` på `landing.py`, `website.py`, `i18n_routing.py`, `server.py` og den nye testen: OK.
- `landing.build_landing_page(...)` for th/no/en: alle tre rendrer. Borte: «Online nå», «VIDEO PLACEHOLDER», «2 000 spørsmål med bilder», 👍-tall og relative anmeldelsesdatoer. `1 200+` og SVV-disclaimer finnes.
- `website.privacy()`, `terms()` og `support()` rendrer; `/privacy`, `/terms`, `/support` svarer 200; ni lokaliserte ruter svarer 301.
- På app-nivå: `/th`, `/no`, `/en` og `/app` svarer 200 med riktig `data-current-lang`; `/no/privacy` svarer 301; `/api/questions/stats` er offentlig (503 uten database, samme vern som andre `/api`-ruter).
- `server.py` importeres uten feil med testmiljøvariabler.
- Sikkerhetsheadere settes på en ekte respons, og 32 kall til `/api/auth/login` gir 429.
- Rate limit dekker 11 endepunkter, inkludert `/api/documents/*`.
- JWT fail-closed: med `RAILWAY_PROJECT_ID` satt og uten `JWT_SECRET` kaster importen `RuntimeError`.

## Ikke gjort / blokkert

- **Ikke deployet.** Produksjonspublisering krever Michaels GODKJENT for det konkrete omfanget.
- **Support-e-post:** `SUPPORT_EMAIL` er satt til `support@thai2drive.no`. Adressen må opprettes og overvåkes før deploy.
- **Org.nr./adresse:** `ORG_NUMBER` og `ORG_ADDRESS` er ikke satt, fordi det ikke finnes et org.nr. å oppgi. Må avklares (privatperson eller registrert virksomhet).
- **Dokumentendepunkter uten innlogging:** `/api/documents/*` tar imot filer uten auth. Nå rate-begrenset, men bør vurderes stengt i fase 1.
- **Full juridisk oversettelse:** Thai/engelsk versjon av personvern, vilkår og support gjenstår. Nå får brukeren en norsk side via 301 i stedet for 404. Dette må kvalitetssikres av thaitalende/juridisk person.
- **Dynamiske tall:** `/api/questions/stats` finnes, men landingssiden bruker fortsatt hardkodede tall (1 200+). Faktiske tall 2026-12-02: 2224 / 1315. Neste steg er å hente dem fra endepunktet.
- **CSP:** bare report-only. Håndhevet CSP krever at inline JS/CSS splittes opp.
- **Rate limiting:** per instans, ikke global. Bør suppleres med Railway/edge-limit.
- **AI/TTS-hendelser:** ikke instrumentert ennå.
- **PWA/offline, gratis full prøve, FREE30 på landingssiden, SEO-guider, app-butikk:** ikke startet i denne leveransen.

## Neste steg

1. Michael godkjenner omfanget for produksjonspublisering.
2. Sett `ORG_NUMBER`/`ORG_ADDRESS` i Railway når avtaleparten er avklart, og `SEGMENT_WRITE_KEY`.
3. Kjør en isolert røyktest av `/privacy`, `/terms`, `/support`, `/api/questions/stats`, sikkerhetsheadere og rate limiting.
4. Publiser bare etter GODKJENT.
5. Deretter fase 1: gratis full øvingsprøve, FREE30 på landingssiden, PWA/offline og onboarding.


### Utenfor fase 0 (ikke med i PR-en)

- `backend/server.py` har ikke-committede `admin/insights/*`-endepunkter (`admin_insights.py`). De hører til en annen oppgave og er bevisst ikke stagert.
- En løs, gammel `server.py` i repo-roten er ikke stagert og bør slettes eller ignoreres.
- Thai-tekstene er ikke lest av en thaitalende ennå (krav før GODKJENT).
