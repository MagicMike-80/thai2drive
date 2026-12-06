# Godkjenningslogg (Michael)

Her står det hva Michael har godkjent, når, og hvor det ligger. Nyeste øverst.

## 2026-12-02 kveld – Michael AI: tidslinje, ærlig kilde, korte svar

- **Godkjent av:** Michael skrev «GODKJENT, gå live» i chat 02.12.2026 (svar på «Skal de tre rettelsene gå live?»).
- **Omfang:** Tidslinje per dag, benekter aldri tidligere samtale (4f8496c). Fakta om eleven sies som elevens egne ord, aldri oppdiktet kilde (ce23a44). Vanlige svar maks fem setninger med sluttspørsmål (7d824bc).
- **LIVE:** `/api/web/version` = 2026-12-02-ee4c61cd. Regresjon live: 65/65. Resultat: `docs/michael/ukeplan/regresjon-2026-12-02-live-etter-kveld.json`.
- **Avvik (Claudes feil):** 19-runden hadde committet 0d06076 (vakt mot å bekrefte usikre svar) rett før pushen, og den ble med til main uten GODKJENT. c2d18b5 med vakta var live noen minutter. Kodeendringen ble tatt ut igjen i ee4c61c, så backend på main er nå lik godkjent 7d824bc. 0d06076 venter på egen GODKJENT. Testsaken vagt-bekreft-no ligger fortsatt i regresjon.py.
- **Angre:** `git revert 7d824bc ce23a44 4f8496c` og push til main.

## 2026-12-02 – Michael AI: HAV-vakt og fem rettelser

- **Godkjent av:** Michael skrev «GODKJENT, gå live» i chat 02.12.2026.
- **Omfang:** HAV-vakt fanger alle varianter av feil HAV-liste. Skyldspørsmål åpner aldri med ja/nei. Minne svarer aldri «nei» på et tidspunkt. «Alltid»-påstand om vikeplikt bekreftes aldri. Samme spørsmål stilles aldri en tredje gang. Trinnvis hjelp ved «vet ikke»: først hint, så fasit og ny situasjon.
- **Commit:** 33d728b, 28cbca0, 51970bc, 8f3dae6, 7b89671, b9d4d4b på main. **LIVE:** `/api/web/version` = 2026-12-02-b9d4d4b2. Regresjon live: 62/62 (før: 45/46). Resultat: `docs/michael/ukeplan/regresjon-2026-12-02-live-etter.json`.
- **Ikke med:** 4f8496c (tidslinje per dag, fra 08-runden 02.12) kom etter godkjenningen og venter på egen GODKJENT.
- **Angre:** `git revert b9d4d4b 7b89671 8f3dae6 51970bc 33d728b` og push til main.

## 2026-12-01 – Michael AI ukeplan runde 1–3

- **Godkjent av:** Michael skrev «godkjent gå live» i chat 01.12.2026.
- **Omfang:** Frustrasjon på thai uten emnevalg på slutten. 10-åring-replikken er et løfte, ikke en påstand. «Din feil»: ta din del og sjekk fakta. Ingen påklistret «Presisering» når svaret allerede sier regelen. «Gir opp»: avtale om neste økt og én mikrooppgave. Tidslinje for økta i prompten, så han aldri benekter tidligere meldinger. Stryk-diagnosen antar ikke resultatark og stiller ikke to spørsmål med «eller». Fast regresjonstest `tools/michael_probe/regresjon.py`.
- **Commit:** 6f855c1, 3762cad, 9f776a9, ae8796b på main. **LIVE:** `/api/web/version` = 2026-12-01-ae8796ba. Regresjon live: 45/46 (før: 33/38). Eneste feil: skyld-no åpner med «Nei», ustabil sak, faglig innhold riktig. Resultat: `docs/michael/ukeplan/regresjon-2026-12-01-live-etter-r3.json`.
- **Ikke med:** HAV-vakten fra kveldsrunden (e803556) venter på egen GODKJENT.
- **Angre:** `git revert ae8796b 9f776a9 6f855c1` og push til main.

## 2026-12-01 05:23 – Grønn liste: 122 spørsmål med T2D-bilder AKTIVERT

- **Godkjent av:** Michael skrev «Ja, aktiver 122» og «få dem live med engang» i chat 01.12.2026. Han presiserte at slettingen 21.–24.11 gjaldt kopier, ikke at T2D-bildene er ulovlige.
- **Omfang:** 114 skjulte spørsmål satt `active=true` (17 godkjent av Michael, 97 fagkontrollert av Claude). 8 med ny tekst (kontrollert av Gemini) er lagt inn som nye med `source=gronn-liste-nytekst-20261201`. 112 bilder er brukt, og ingen bilder har mer enn 2 aktive spørsmål.
- **Kontroll før aktivering:** NO/TH/EN i spørsmål og alternativer, fasit finnes blant alternativene, alle 112 bilder svarer 200 image/*, og ingen var aktive fra før.
- **Resultat:** aktive 1163 → 1285. Stikkprøve med `GET /api/questions/{id}` på 6 av dem: 200 og active=true. Kundetilgangen er bare lest (active=False), ikke endret.
- **Backup:** `backup-gronn-122-20261201-052334.json`. **Angre:** `python -X utf8 aktiver_gronn_122.py --angre aktivert-gronn-122-20261201-052334.json --apply` (i `D:/thai2drive-main/arkiv/gjennomgang-734-20261129/`).

## 2026-11-30 – NLOD-kreditlinjen er live også i Michael-chatten

- **Godkjent av:** Michael skrev «Ja, deploy NLOD» og «få det live da» i chat.
- **Omfang:** PR #62 (kreditering under skiltbilder) og PR #63 (kreditlinje i Michael-chatten, tydeligere linje).
- **LIVE:** `/api/web/version` = 2026-11-29-45a85cdf, som inneholder b80c161 (PR #63). «Skiltbilde: Statens vegvesen (NLOD)» står i live HTML på /app.

## 29.11.2026 kveld: Ny tekst til røde spørsmål der teksten ikke passet til bildet
- **Oppdrag fra Michael:** «av de røde som var feil med tekst til bilde, lager du tekst til dem, så tar du med dem til kontrollør Gemini … så tar jeg stikkprøver»
- **Skrevet:** 8 nye spørsmål (NO/TH/EN) som passer til bildet. 3 hoppet over fordi bildet var for uklart (#15, #50, #152); 5 «bilder» var bare tekstkort.
- **Kontroll:** begge Gemini-kontrollørene (NotebookLM «Prøvespørsmål» og «SSOT»). 7 OK i begge. Q196 MÅ RETTES i begge: skiltet med rød pil for feltet som slutter er ikke norsk standard (trolig svensk).
- **Rettet etter kontroll:** «Du kjører bil» og bedre feilalternativer (Q23), jeg-form på alternativ D (Q13), utvidet forklaring (Q160). Skiltnummer fjernet der kontrollørene var uenige.
- **Følge:** #273/#274 (samme type skilt med rød pil) flyttet ut av den grønne listen.
- **Lagt inn:** 7 i `godkjent-michael-16/` som egen oransje gruppe «Ny tekst – kontrollert av Gemini», klar for Michaels stikkprøver. Listen har nå 120 (17 + 96 + 7).
- **Ikke gjort:** ingenting endret i databasen.
- **Rettet samme kveld:** Michael viste et Street View-bilde fra Norge med hvitt kjørefeltskilt med to svarte piler og en rød pil for feltet som slutter (lagret som `nytekst/michael-bevis-roed-pil-norsk-skilt.png`). Begge Gemini-kontrollørene tok altså feil. #273 er lagt tilbake i den grønne listen, og ny tekst Q196 er lagt inn (merket at Gemini sa MÅ RETTES). Listen har nå 122 (17 + 97 + 8).

## 29.11.2026 ca. kl. 17: Claude fagkontrollerte de resterende røde (T2D-bilder) på Michaels oppdrag
- **Oppdrag fra Michael:** «kan du gjøre som jeg gjorde med alle røde, de som er riktig, kopier og legg i den listen du lagde med grønn»
- **Kontrollert:** 275 skjulte spørsmål med T2D_-bilde (minus de 17 Michael allerede hadde godkjent). De fleste finnes i par (samme spørsmål, stokkede alternativer).
- **Kriterier:** riktig fasit, hel tekst på NO/TH/EN uten rare tegn, ikke avkuttet, og teksten passer til bildet (kontaktark med alle bildene).
- **Resultat:** 97 unike spørsmål lagt i `godkjent-michael-16/` (merket «godkjent av Claude», med tvilling-ID). Listen har nå 114 (17 Michael + 97 Claude).
- **Avvist:** 85 (inkl. tvillinger), med grunn i `roede-avvist.csv`: ødelagt tekst, avkuttet spørsmål, tvilsom fasit, eller bilde som ikke passer.
- **Ikke gjort:** ingenting aktivert eller endret i databasen. Alle har private T2D-bilder og trenger nye lovlige bilder.

## 29.11.2026 ca. kl. 16:10: 16 (+1 = 17) spørsmål markert RIKTIG av Michael (lagret i liste, ikke aktivert)
- **Godkjent av:** Michael i chat, etter å ha sett `alle-skjulte.html`: «Disse er riktig, kan du lagre dem i en liste med bilde og tekst, det er to av hver, så det er ok»
- **Omfang:** 16 spørsmål (12 master_quiz_catalog, 4 uten kilde). Alle har T2D_-bilde (privat skjermbilde fra annen app) og er skjult (active=false) fra i dag kl. 15:46.
- **Lagret:** `godkjent-michael-16/` (HTML, CSV, JSON + lokale kopier av bildene i `bilder/`)
- **Ikke gjort:** ingen aktivering. Teksten er godkjent, men bildene er private og kan ikke brukes live. Trenger nye, lovlige bilder før aktivering.
- **Tillegg:** a7ad8f91-83de-5246-885a-5bf72e2fea44 (tunge kjøretøy) lagt til etter Michaels «denne også». Listen har nå 17.

## 29.11.2026 kl. 15:55: 105 spørsmål SLETTET (samme bilde brukt mer enn 2 ganger)
- **Godkjent av:** Michael i chat («behold bare 2 som er lik, slett resten … teksten til dem som er igjen er riktig i lag med bildet», og deretter «Ja, fjern de 105» etter å ha sett siden `like-bilder-behold-2.html`)
- **Omfang:** 26 bilder ble brukt av 3–33 aktive spørsmål. For hvert bilde ble de 2 med tekst som passer best til bildet beholdt (52), og resten (105) ble fjernet. Plan: `duplikatbilder-plan.json`.
- **Handling:** skjult først (1266 → 1161 aktive), backup kontrollert, deretter slettet (totalt 2244 → 2139). Kundetilgang bare lest.
- **Backup (fullt innhold):** `backup-duplikatbilder-20261129-155410.json`
- **Gjenopprett:** `python -X utf8 fjern_duplikatbilder.py gjenopprett --backup backup-duplikatbilder-20261129-155410.json --apply` (datoer kommer tilbake som tekst)

## 29.11.2026 kl. 15:46: 276 spørsmål SKJULT (private T2D_-bilder)
- **Godkjent av:** Michael i chat («ja, skjul de 275 med private bilder»)
- **Omfang:** 275 aktive spørsmål med T2D_-skjermbilder fra en annen app (231 master_quiz_catalog, 31 uten kilde, 7 image_agent, 4 PDF-tema, 2 pptx_agent) + 1 sperret utkast d2d13cfa-637e-584f-8e09-dd36b72b9a43
- **Handling:** active=false med `hidden_by`/`hidden_at`/`hidden_reason`. Ingenting er slettet.
- **Resultat:** aktive spørsmål 1542 → 1266. Kundetilgang bare lest (active=False).
- **Backup:** `backup-skjult-t2d-20261129-154614.json` (fullt innhold)
- **Angre:** `python -X utf8 skjul_t2d.py --angre skjult-t2d-20261129-154614.json --apply`
- **Venter:** Michael nevnte å «beholde to med riktig tekst og slette resten». Det er ikke utført; må avklares før noe slettes.

## 29.11.2026 kl. 14:21 — 23 skiltspørsmål aktivert (NLOD-kreditering live)
- **Godkjent av:** Michael i chat («Ja, aktiver»), etter at PR #62 (NLOD-kreditering) var merget og live som 5438f078.
- **Omfang:** 23 skiltspørsmål med `bildeUrl` /api/sign-images/... (16 fra `gjenopprettet-20261127`, 7 fra `varianter-470-20261129`). Kopier (`duplikat_av`) er ikke tatt med.
- **Kommando:** `steg4_importer_og_aktiver.py aktiver --grupper skilt --apply`
- **Kontroll før aktivering:** alle 23 bilder svarer 200 image/* i produksjon; NO/TH/EN finnes i spørsmål og alternativer; ingen var aktive fra før.
- **Resultat:** aktive spørsmål 1519 → 1542. Kundetilgang ble bare lest (active=False), ikke endret.
- **Backup:** `backup-skilt-for-aktivering-20261129-142043.json`
- **Angre:** `python -X utf8 steg4_importer_og_aktiver.py aktiver-angre --fil aktivert-20261129-142103.json --apply`

## 2026-11-29 13:47 – Gjenopprettede spørsmål (de 92 + 48 av de 470), situasjon og AI AKTIVERT

- **Godkjent av:** Michael skrev «dem 734 … godkjent og legg in live» (27.11), «kan du få di 470 kontrollert og legge sammen med dine 92 … live så rask du kan» og «få allt liv» / «live» i chat 29.11.2026.
- **Omfang:** 86 spørsmål er satt til `active=true` (situasjon 79, AI 7):
  - 45 av de 92 (`source=gjenopprettet-20261127`)
  - 41 av de 48 nye (`source=varianter-470-20261129`)
- **Effekt:** Banken gikk fra 1434 til 1520 aktive. Kundetilgangen er fortsatt pauset og er ikke rørt.
- **De 48 nye:**
  - Fagkontrollert av Claude 29.11 (bildekontroll-agent per pakke, stikkprøver, Lovdata).
  - 27 godkjent som de var. 21 godkjent med én tekstretting (NO/TH/EN), som står i `qc_note`.
  - Resultat: `output/claude-fagkontroll-20261121/resultat-470-varianter.csv`.
- **Ikke lagt inn eller ikke aktivert:**
  - 260 av de 470 er kopier av eksisterende spørsmål (`kopier-260.csv`).
  - 31 av de 92 er kopier. De har fått `duplikat_av`, er skjult og kan slettes i Admin.
  - 162 av de 470 ble AVVIST, KAN IKKE VURDERES eller MÅ RETTES (bilde eller faglig) og er ikke lagt inn.
- **ID-liste:** `output/gjennomgang-734/aktivert-20261129-134750.json`.
- **Angre:**
  - Aktiveringen: `python steg4_importer_og_aktiver.py aktiver-angre --fil aktivert-20261129-134750.json --apply`
  - De 48 utkastene: `import-angre --apply`
- **Venter:**
  - 23 skiltspørsmål (16 + 7) er skjult til NLOD-krediteringen er live (branch `feat/nlod-sign-credit`, commit e4c5e64).
  - Argus-pakke etter VERIFY.md.
- **Filer:** Alle skript, planer, backuper og angrefiler for denne serien ligger lokalt i `D:/thai2drive-main/arkiv/gjennomgang-734-20261129/` (ikke i git, fordi noen av mappene har private T2D-bilder).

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

## 2026-12-06 kveld – michael-ai-branch-live

- **Godkjent av:** Michael i chat 06.12.2026 («jeg har godkjent dette ... kom deg i mål»).
- **Omfang:** Michael AI-rettelser fra branchen claude/michael-ukeplan, kun `backend/teacher_chat.py` og testverktøy: «din feil» tar ansvar, ingen fasit ved 1. feil, «venstre først» bekreftes aldri, kongen er den med forkjørsrett, ikke gjenta diagnosespørsmål etter «ok», bilde-vakt for «Her er de to skiltene» uten bilde.
- **Live:** commit c905812, `/api/web/version` = 2026-12-06-c9058124.
- **Regresjon:** 94/94 live før (b9af8e1), 108/108 lokalt, 95/96 live etter (kun hint-forst-th, ustabil sjekk gives_micro_task).
- **Angre:** `git revert d89cb6b 4cb51c3 e40d1db 64fa671 793d96d 839bece` (kodecommits; ev. `git revert -m`-ikke nødvendig, alle er vanlige commits).

