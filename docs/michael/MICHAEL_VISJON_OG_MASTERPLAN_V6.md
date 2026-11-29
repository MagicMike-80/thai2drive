# Michaels visjon og Masterplan V6 – Thai2Drive

Samlet referanse lagret 2026-11-24. Del 1 og del 2 er Michaels egne tekster, gjengitt som de ble limt inn. Del 3 er Claudes kodegjennomgang samme dag (kun lesing). Ved motstrid gjelder `CLAUDE.md` og Michaels siste bestilling.

---

# DEL 1. Michaels opprinnelige drøm – Thai2Drive

Jeg heter Michael og har 16 års erfaring som trafikklærer.

Thai2Drive er ikke bare en teoriapp.

Jeg ønsker å bygge en digital trafikkskole for thailendere som skal ta norsk førerkort. (Presisering fra Michael 2026-11-24: appen skal også være best for norske elever.)

Appen skal undervise på norsk, thai og engelsk og hjelpe elevene til å forstå trafikkreglene, ikke bare pugge fasitsvar.

Michael AI skal være hjertet i undervisningen.

Han skal forstå eleven, oppdage misforståelser, gi gradvise hint, forklare på forskjellige måter og kontrollere om eleven faktisk har forstått.

Jeg ønsker at han skal undervise naturlig, slik jeg selv gjør som trafikklærer.

Han skal bruke alt relevant og godkjent undervisningsmateriale som allerede finnes i Thai2Drive: trafikkskilt, bilder, videoer, lærebok, teorioppgaver og pedagogiske verktøy.

Min viktigste langsiktige visjon er Michael Trafikklab.

Jeg ønsker tre interaktive grunnkryss med korrekt norsk veigeometri, skilt og oppmerking.

Både Michael AI og eleven skal kunne flytte biler, plassere skilt, endre blinklys, tegne og undersøke trafikksituasjoner på samme tavle.

Michael skal kunne si «Se her, jeg skal vise deg», og faktisk vise hva han mener.

Dette er ikke et nytt forslag. Det er et produktmål jeg allerede har bestemt.

Jeg ønsker også naturlig tale, helst med min egen stemme, på norsk, thai og engelsk.

AI-teamet må ikke miste denne helheten når det arbeider med enkeltoppgaver som V6, quizbilder eller databasen.

## Arbeidsregler

- Bruk mine originale planer og dokumenter.
- Skill mellom det som er planlagt, implementert, testet og live.
- Ikke bygg samme funksjon på nytt når den allerede finnes.
- Ikke gjør V6 til en isolert flervalgscoach som aldri kan utvikles til den naturlige trafikklæreren jeg ønsker.
- Ikke stopp gode bilder på grunn av unødvendig perfeksjonisme.
- Bruk offisielle norske trafikkilder.
- Ikke endre produksjon uten min godkjenning.

Mitt endelige mål er at en elev skal kunne lære norsk trafikkteori med en digital trafikklærer som snakker, forklarer, viser, tegner, tilpasser seg eleven og hjelper eleven til virkelig å forstå trafikken.

Det er denne Thai2Drive jeg ønsker å bygge.

---

# DEL 2. Michael AI – Masterplan V6

Thai2Drive | Samlet prosjektstatus og utviklingsmål | 23. november 2026

## 1. Den opprinnelige drømmen din

Du vil ikke bygge en vanlig chatbot som svarer på teorispørsmål.

Du vil bygge en digital trafikklærer med din undervisningsstil og dine 16 års erfaring.

En elev skal kunne åpne Thai2Drive og føle at en ekte trafikklærer hjelper dem.

Michael AI skal kunne:

- Snakke naturlig med eleven.
- Undervise på norsk, thai og engelsk.
- Forstå hvorfor eleven svarer feil.
- Bruke praktiske eksempler fra trafikken.
- Forklare samme regel på forskjellige måter.
- Huske hva eleven har forstått og strever med.
- Bruke eksisterende trafikkskilt, bilder, lyd og video.
- Etter hvert bruke en interaktiv trafikktavle sammen med eleven.

Det store målet er ikke at eleven husker fasiten. Det er at eleven forstår hvordan trafikken fungerer.

## 2. Michaels pedagogiske personlighet

Du har vært tydelig på hvordan Michael skal opptre.

Han skal være en rolig, erfaren og naturlig trafikklærer.

Han skal ikke snakke som en jurist, og heller ikke behandle voksne elever som barn.

### Undervisningsmetoden

Når en elev svarer feil, skal Michael:

1. Finne ut hva eleven faktisk har misforstått.
2. Anerkjenne det eleven allerede har forstått.
3. Gi et lite hint.
4. Stille ett relevant spørsmål.
5. Vurdere elevens nye svar.
6. Forklare på en annen måte dersom eleven fortsatt står fast.
7. Gi fasiten når det er nødvendig.
8. Kontrollere at eleven faktisk har forstått.

Dette er grunnlaget for den adaptive undervisningen.

### Eksempel

Elev: «Jeg stopper ved stoppskiltet, men trenger bare å vike for biler fra høyre.»

Michael: «Du har forstått at du må stoppe helt. Bra. Men se for deg en bil som kommer fra venstre. Hvis den må bremse fordi du kjører ut, har du da overholdt vikeplikten?»

Dette er typen naturlig veiledning du ønsker.

## 3. Utviklingen fra V1 til V6

| Versjon | Hovedmål | Dokumentert status |
|---|---|---|
| V1 | Vanlig samtale med Michael | Historisk utviklingsfase |
| V2 | Koble Michael til innholdet i appen | Delvis dokumentert |
| V3 | Minipraksis og elevveiledning | Delvis dokumentert |
| V4 | Tilpasset undervisning og svake temaer | Tidligere implementasjon undersøkt |
| V5 | Tale, video, bilder og adaptiv undervisning | Flere deler fortsatt uavklarte |
| V6 | Naturlig samtale, trygg fagkontroll og forståelse | Implementert og testet lokalt, ikke bekreftet LIVE |

V6 skal bygge videre på eksisterende Michael AI, ikke erstatte hele systemet med en ny chatbot.

## 4. Teknisk arkitektur for V6

Vi har arbeidet med en løsning som kombinerer to forskjellige oppgaver.

### A. Språkmodellen

DeepSeek har vært brukt til å forstå elevens meldinger og senere også formulere lærerreplikker.

Den skal bidra til:

- Naturlig samtale.
- Tolkning av elevens egne ord.
- Oppdagelse av misforståelser.
- Forklaringer tilpasset elevens nivå.
- Oppfølging gjennom flere meldinger.

### B. V6s faglige sikkerhetslag

Dette skal kontrollere:

- Hvilket spørsmål eleven arbeider med.
- Godkjent fasit og forklaring.
- Godkjente trafikklærerkilder.
- Elevens valgte språk.
- Sesjon og brukeridentitet.
- Tilgangsnivå og kvoter.
- Hvilke undervisningstrinn eleven har gjennomført.

Hovedprinsipp: Språkmodellen skal gjøre Michael naturlig, men skal ikke få finne på trafikkregler eller endre godkjente fasiter.

## 5. Den første godkjente V6-oppgaven

Vi valgte stoppskilt 204 som den første undervisningsoppgaven.

Du godkjente:

| Innhold | Status |
|---|---|
| Norsk spørsmål og fasit B | Godkjent |
| Norske hint N1–N7 | Godkjent |
| Alle 12 thailandske tekstdeler | Godkjent |
| Engelske tekster og korrigert E6 | Godkjent |
| Pedagogisk hintprogresjon | Spesifisert og testet |
| Produksjonspublisering | Ikke bekreftet |

Den godkjente oppgaven fikk produksjonskandidat-ID: 1b98ff10-b1c5-4ef0-b603-65f531e620a4

Godkjenningssystemet bruker innholdshash og egne språkhashverdier for veiledningen.

Formålet er at ingen skal kunne endre godkjent tekst uten at systemet oppdager det.

## 6. Hva Codex faktisk fikk til

I løpet av utviklingen rapporterte Codex flere beståtte isolerte tester.

Blant annet:

- Ni elevforløp for gjest, gratisbruker og Premium på tre språk.
- Sesjonsisolasjon og tilgangskontroll.
- Hint tilpasset feil svaralternativ.
- Samtaler med ekte DeepSeek.
- Samtalehistorikk innenfor samme økt.
- Modellfeil og tidsavbrudd.
- Begrenset pilottilgang til én testkonto.

GitHub CI besto også på en rekke nyere V6-commits.

Et viktig resultat var at Michael etter hvert fikk en lokal samtaletest der språkmodellen kunne formulere naturlige lærerreplikker.

Dette er dokumentert som lokalt testet, ikke som en ferdig produksjonsfunksjon.

## 7. Din personlige test av Michael V6

Dette er særlig viktig fordi vi ikke bare stoler på automatiske tester.

Du prøvde Michael i nettleseren og stilte naturlige spørsmål.

### Resultatet

| Ditt spørsmål | Michaels reaksjon | Vurdering |
|---|---|---|
| Hvorfor stoppe når veien er tom? | Forklarte full stans | OK |
| Jeg trodde jeg bare måtte vike for høyre | Ga et generelt spørsmål om stopplinjen | Ikke bra |
| Hva om bilen fra venstre må bremse? | Fokuserte for mye på stopplikten | Ikke bra |
| Jeg må stoppe og vike for begge retninger | Bekreftet regelen | OK |
| Forklar enklere | Ga en kortere forklaring | Delvis |
| Hva med rundkjøring? | Ville tilbake til stoppskiltoppgaven | Ikke bra |
| Jeg skjønner det nå | Gjentok stopplinjeregelen | Ikke bra |

Din test avslørte at Michael fortsatt var for bundet til selve stoppskiltoppgaven.

Han måtte bli bedre til å forstå samtalen som en helhet.

## 8. De viktigste pedagogiske feilene

Vi bestemte at følgende problemer måtte forbedres.

- **Forståelse:** Michael må oppdage forskjellen mellom et riktig svar og en riktig begrunnelse. Et riktig alternativ med en feil forklaring betyr ikke at eleven har forstått.
- **Samtalehukommelse:** Han må huske elevens tidligere resonnementer, slik at han ikke stiller de samme spørsmålene om igjen.
- **Anerkjennelse:** Når eleven faktisk har forstått, skal Michael kunne anerkjenne dette og avslutte læringssekvensen naturlig.
- **Forklaringsmetoder:** Hvis eleven ikke forstår, skal Michael forsøke en annen forklaring i stedet for bare å gjenta samme regel.
- **Temaoverganger:** Michael skal kunne diskutere andre trafikktemaer når godkjent fagstoff finnes. Hvis stoffet mangler, skal han forklare begrensningen naturlig.

Dette er fortsatt sentrale akseptkrav. Det finnes ikke ferske tester som viser at alle er løst.

## 9. Språkmodellen – DeepSeek eller GPT?

Planen var å sammenligne DeepSeek med en GPT-modell.

| Kriterium | Hva som må undersøkes |
|---|---|
| Naturlig samtale | Føles Michael som en ekte lærer? |
| Norsk | Forstår og forklarer riktig |
| Thai | Naturlig, forståelig og konsekvent språk |
| Engelsk | Tydelig pedagogisk dialog |
| Faglig presisjon | Ingen oppdiktede trafikkregler |
| Hukommelse | Følger elevens resonnement |
| Kostnad | Pris per elevsamtale |
| Svartid | Eleven får svar uten unødvendig venting |

Status: Modellbyttet til GPT er ikke dokumentert gjennomført. Det er heller ikke bevist at GPT nødvendigvis blir bedre. Det må undersøkes gjennom sammenlignbare tester.

## 10. Michael AI skal bruke alt som allerede finnes i Thai2Drive

Michael tidligere kunne vise trafikkskilt, men funksjonen forsvant. Du ønsker at dette kommer tilbake, og at Michael etter hvert kan bruke:

- Eksisterende trafikkskilt.
- Godkjente quizbilder.
- Bilder og videoer fra undervisningsmaterialet om trafikkreglene § 7.
- Godkjente forklaringer fra læreboken.
- Stopplengdeverktøyet.
- Andre eksisterende pedagogiske funksjoner.

Michael skal velge relevant materiale ut fra hva eleven trenger hjelp til.

Vi skal ikke lage nye bilder dersom et relevant, godkjent bilde allerede finnes.

## 11. Michael Trafikklab – den store visuelle visjonen

Basert på 4T Trafikkalt.

### De tre grunnkryssene

Forskjellige veikryss som kan endres og brukes til mange trafikksituasjoner:

- Ett eller to kjørefelt.
- Mulighet til å endre antall veiarmer.
- T-kryss.
- Rundkjøring.
- Forkjørsvei.
- Vikeplikt og stoppskilt.
- Trafikklys.
- Biler og lastebiler.
- Blinklys.
- Tegning, visking og markeringer.

Originalmaterialet er dokumentert i PDF-en med Michaels egne ord og de 58 4T-bildene.

### Det nye hovedkravet

Michael AI skal selv kunne bruke trafikktavlen mens han underviser.

Eksempel:

Elev: «Hvorfor må jeg vike for bilen fra høyre?»

Michael: «Se her, jeg skal vise deg.»

Michael åpner et kryss, plasserer bil A og B og viser situasjonen. Eleven flytter deretter bil B. Michael skal forstå endringen og forklare hvordan den påvirker vikeplikten.

Dette krever en strukturert, sikker kobling mellom tavlen og Michael AI.

Status: Produktmålet er bestemt av Michael. En prototype er tidligere rapportert bygget, men den ferdige integrasjonen med Michael AI er ikke dokumentert LIVE.

## 12. Adaptiv undervisning og elevprogresjon

Når grunnleggende samtale fungerer godt, skal Michael kunne bruke elevens dokumenterte progresjon. Han bør kunne forstå:

- Hvilke temaer eleven stadig svarer feil på.
- Om eleven trenger bilder fremfor tekst.
- Om eleven har forstått en regel tidligere.
- Om eleven trenger en enklere forklaring.
- Når eleven er klar for vanskeligere oppgaver.

To elever som har forskjellige problemer, skal ikke automatisk få samme undervisning. Dette skal bygges med tydelig elevtilknytning og personvern.

## 13. Lyd, tale og video

Michael skal kunne snakke med eleven, helst med Michaels egen stemme på norsk, thai og engelsk.

- Tidligere taleopptak.
- ElevenLabs og andre TTS-alternativer.
- Bedre norsk uttale.
- Naturlig thai-tale.
- Kontroll over kostnadene ved lydgenerering.

Lyd, bilde og video skal støtte undervisningen når det faktisk gir bedre forståelse. Ikke dokumentert ferdig som en samlet V6-funksjon.

## 14. Arbeidsfordeling i AI-teamet

| Ansvar | Rolle |
|---|---|
| Michael | Produkteier og faglig godkjenner |
| ChatGPT | Koordinering, prioritering og kvalitet |
| Codex | Kode, integrasjon, sikkerhet og testing |
| Claude | Pedagogisk kontroll og naturlige samtaler |
| Kai | Trafikkfaglig utfordring og kontroll |
| Ploy | Thai-språk og elevforståelse |
| Gemini/NotebookLM | Kildebasert forskning og eksisterende kunnskap |
| Argus | Uavhengig sluttkontroll |

Ingen rapport fra en annen agent skal automatisk regnes som korrekt. Vi skal bevare godkjent arbeid, og agenter skal ikke endre samme kode samtidig uten koordinering.

## 15. Sikkerhet og produksjon

Før V6 åpnes for elever skal vi ha dokumentert:

- Godkjent faginnhold.
- Naturlig og korrekt dialog.
- Sesjonsisolasjon.
- Språkisolasjon.
- Trygg håndtering av elevprogresjon.
- Kontrollert tilgang for gjest, gratis og Premium.
- Regresjonstester.
- Trygg tilbakeføring.
- Faktisk deployverifisering.
- Michaels endelige godkjenning.

Den separate oppryddingen i de 604 problematiske quizspørsmålene må ikke blandes ukontrollert inn i V6-publiseringen.

## 16. Hvor står vi egentlig? (ChatGPTs status 23. nov.)

| Delprosjekt | Status |
|---|---|
| V6-arkitektur | IMPLEMENTERT |
| Godkjent stoppskiltoppgave | GODKJENT |
| Sesjonsbundet dialog | TESTET lokalt |
| DeepSeek som samtalemodell | TESTET lokalt |
| Pedagogisk forståelse | DELVIS TESTET |
| GPT-sammenligning | PLANLAGT |
| Visualisering med eksisterende skilt | Status må verifiseres |
| Trafikklab integrert med Michael AI | IKKE BEKREFTET |
| Tale og multimodal undervisning | DELVIS / UKJENT |
| Michael V6 i produksjon | IKKE BEKREFTET LIVE |

## 17. Anbefalt videre rekkefølge

- **Fase 1 – Fullfør naturlig samtale.** Michael skal forstå elevens resonnement, forklare variert og vite når eleven har lært.
- **Fase 2 – Michaels personlige kvalitetstest.** Realistiske samtaler på norsk og thai.
- **Fase 3 – Kontrollert V6-pilot.** Begrenset tilgang etter dokumenterte tester og egen godkjenning.
- **Fase 4 – Koble inn eksisterende læremateriell.** Trafikkskilt, bilder og godkjente forklaringer.
- **Fase 5 – Trafikklab.** Michael og eleven bygger og endrer trafikksituasjoner på samme tavle.
- **Fase 6 – Videre adaptiv undervisning, tale og video.**

Hovedprioriteten i Thai2Drive kan fortsatt være opprydding av spørsmål og bilder før ordinær elevåpning.

### Det viktigste av alt

Michael AI skal ikke bare kunne gi riktig svar. Han skal forstå hvorfor eleven tenker feil, vise hvordan trafikken fungerer og hjelpe eleven til å finne riktig løsning selv.

Det er forskjellen mellom en teoriapp og den digitale trafikklæreren du ønsker å bygge.

---

# DEL 3. Claudes kodegjennomgang 2026-11-24 (kun lesing, ingenting testet eller kjørt)

## Hvor V6 faktisk ligger

- V6-commitene (siste `4f0cd27`, 20. nov) ligger bare på branchen `test/michael-v6-isolation`. De er verken i arbeidsbranchen eller i `origin/main`.
- `backend/teacher_chat.py` har V6-felt i arbeidskopien, men er endret og ikke committet.
- Det er ikke bekreftet at noe er deployet.

## Plan mot kode

| Punkt i planen | Status i repoet | Merknad |
|---|---|---|
| V6-arkitektur | IMPLEMENTERT | `michael_v6_policy.py`, `michael_v6_quota.py`, 7 testfiler |
| Sikkerhetslag (sesjon, aktør, kvote, språk) | IMPLEMENTERT | Delivery-token, actor-binding, delt kvote |
| Pilot låst til én testkonto | IMPLEMENTERT | Av som standard (`MICHAEL_V6_ENABLED`, `MICHAEL_V6_PREMIUM_PILOT`) |
| Godkjent stoppskiltoppgave | UKJENT | Produksjonskandidat-ID ikke bekreftet funnet |
| DeepSeek som samtalemodell | IMPLEMENTERT | `teacher_chat.py:106-123` |
| GPT-sammenligning | PLANLAGT | Ingen kode eller testharness |
| Naturlig forståelse | DELVIS | Testfiler finnes, ikke kjørt |
| 3-trinns scaffolding i vanlig quiz | IMPLEMENTERT, ikke i bruk | Quizen viser fasit ved første feil |
| Michael viser eksisterende skilt/bilder | IKKE FUNNET | Ingen skiltvisning i `teacher_chat.py` |
| Trafikklab | PLANLAGT | Bare `4tTrafikkalt_tekst.txt`, ingen tavlekode |
| Tale og video | DELVIS | TTS finnes, ingen samlet V6-lyd |
| Michael V6 i produksjon | IKKE BEKREFTET LIVE | Se over |

## Der planen og CLAUDE.md er uenige

- Planen bruker en samtalemodell (anerkjenn, hint, ett spørsmål). `CLAUDE.md` har en fast 3-trinns stige. V6 bruker en tredje (`next_action`). De bør samordnes.
- Forbudet mot AI-svada («Så flott spørsmål», «Lykke til») er ikke implementert noe sted.

## Målet 2000 spørsmål med bilde

- Admin-panelet 2026-11-24: 1447 spørsmål, 1237 med bilde, 85,5 % dekning (rettet etter Michaels overlevering).
- 2000 med bilde krever minst 553 nye spørsmål, ikke bare bilder på de 210 som mangler.
- Bilde og spørsmål godkjennes av Michael sammen. Ingenting skrives til produksjons-DB uten GODKJENT.
