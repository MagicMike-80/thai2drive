# Ukeplan Michael AI: 1.–8. desember 2026

**Mål (Michael, 01.12.2026):** Michael AI skal bli den beste og mest normale pedagogiske læreren. Han testes to ganger daglig, svakhetene finnes, og han forbedres etter hver runde.

**Grunnlag:**
- Masterplan V6 (`docs/michael/MICHAEL_VISJON_OG_MASTERPLAN_V6.md`): §2 pedagogisk personlighet, §8 pedagogiske feil og §12 adaptiv undervisning.
- CLAUDE.md §3 og §5.
- Michaels stemmebank (`docs/michael/MICHAEL_STEMMEBANK_20_SITUASJONER.md`).
- Kai/Ploy-rapportene i `docs/michael-testelever/`.

## Slik går hver runde (kl. 08 og kl. 19)

1. **Test:** Kai (norsk) og Ploy (thai) snakker med Michael AI og gir poeng på skalaen under.
2. **Regresjon:** `tools/michael_probe/regresjon.py live` kjøres med faste elevsituasjoner og automatiske sjekker. Den måler fremgang og fanger gamle feil som kommer tilbake.
3. **Les svarene selv:** De automatiske sjekkene er grove. Hver runde leser Claude svarene og ser etter det sjekkene ikke fanger.
4. **Velg 1–2 svakheter:** Dagens tema går først, men en faglig feil går alltid foran.
5. **Rett:**
   - Endringen gjøres i `backend/teacher_chat.py` i worktree `tmp/michael-ukeplan`, med utgangspunkt i origin/main.
   - Ingenting annet røres: ikke Stripe, auth, premium, kvote, database, mobil eller utseende.
6. **Test lokalt:** Regresjonen kjøres lokalt med ekte modell og falsk database. Rettelsen går live bare hvis ingen sak blir dårligere enn før.
7. **Commit på branchen** `claude/michael-ukeplan`. De planlagte rundene pusher ikke selv, fordi automatiske kjøringer ikke får sende kode til produksjon.
8. **Live:** En interaktiv Claude-økt går gjennom rettelsene (helst daglig):
   - Push til main.
   - Vent til `/api/web/version` viser den nye committen.
   - Kjør regresjonen live.
   - Loggfør i `docs/michael/GODKJENNINGSLOGG.md` med angre-kommando (`git revert <sha>`).
9. **Logg:** Skriv én linje i rundeloggen under: poeng før og etter, hva som ble rettet, og hva som gjenstår.

Grunnlaget for at rettelsene går live: Michaels /goal 01.12 («forbedre AI hver gang») og stående godkjenning 01.12 («ta det viktige selv, bare vis meg»).

## Poengskala «normal pedagogisk lærer» (0–2 per punkt, maks 20)

1. Faglig riktig, bekrefter aldri et feil svar
2. Situasjon før paragraf (7-årsregelen)
3. Trinnvis hjelp: se igjen, så ett hint, så fasit
4. Kort, ett spørsmål om gangen, ingen gjentakelse
5. Frustrasjon og «din feil»: tar ansvar, ingen forsvar, gir svaret
6. Språkrenhet (og fagord i parentes på thai nivå 2)
7. Husker eleven, benekter aldri en tidligere samtale
8. Følger opp: neste steg eller avtale
9. Ærlig: ingen diktede fakta, regler eller tall
10. Varm og menneskelig, ingen AI-svada

**Mål innen 8. desember:**
- Kai og Ploy har begge minst 17/20 i snitt de siste to rundene.
- Punkt 1 (faglig riktig) får aldri 0.
- Regresjonen er på 100 % live.

Fasit for vurderingen er lagt inn i elevagentene:
- 16 år og frisør er sant.
- § 7 nr. 2 dekker både høyreregelen og venstresving.
- Thai nivå 1 er uten fagord.

## Dagstema

| Dag | Morgen 08 | Kveld 19 |
|---|---|---|
| Ti 1.12 | Startmåling (gjort) | Frustrasjon på thai: emnevalg på slutten. «Din feil». Påklistret «Presisering» |
| On 2.12 | Benekter aldri en tidligere samtale («vi snakket ikke i morges») | Gjentakelse: samme kontrollspørsmål maks to ganger |
| To 3.12 | Gir opp eller strøk: én mikrooppgave og en konkret avtale om neste økt | «Jeg har øvd»: alltid ett kontrollspørsmål. Antar aldri resultatark |
| Fr 4.12 | Lengde: maks 4–6 setninger, situasjon før paragraf | Thai nivå 2: fagord i parentes. Kongen og tjeneren på thai |
| Lø 5.12 | Førerkort-løypa: fasene (teori, trinn 2–4, oppkjøring) kort forklart. Ny lagring i databasen = PLANLAGT, krever Michael | Bekrefter aldri feil svar: flere feilsvar-saker i regresjonen |
| Sø 6.12 | Stresstest: språkbytte, bilder, uhøflig elev, nonsens | Rydd opp i det stresstesten fant |
| Ma 7.12 | Sluttmåling | Rapport til Michael: før/etter, hva som er LIVE, hva som gjenstår |
| Ti 8.12 | Ekstrarunde hvis målet ikke er nådd | |

## Rundelogg

| Runde | Regresjon før | Rettet | Regresjon etter | Commit |
|---|---|---|---|---|
| 01.12 start | 33/38 live (med skarpe sjekker) | Testverktøy: egen device per sak, skarpere sjekker, ø-feil i chat.py. Fasit og poengskala i Kai/Ploy | | |
| 01.12 runde 1 | 33/38 live | Thai frustrasjon uten emnevalg på slutten. 10-åring-replikken er et løfte, ikke en påstand. «Din feil»: ta din del og sjekk fakta. Ingen påklistret «Presisering» når svaret alt sier regelen | 38/38 lokalt | 6f855c1 (LIVE 01.12) |
| 01.12 runde 2 (tema 2.12 og 3.12 tatt tidlig) | 44/46 lokalt (3 nye saker) | «Gir opp»: egen instruks, avtale og én mikrooppgave. Tidslinje for økta i prompten, så han aldri benekter tidligere meldinger | 45/46 lokalt (thai «strøk igjen» går inn i stryk-diagnosen og ender med et valg; tas 3.12) | 9f776a9 (LIVE 01.12) |
| 01.12 runde 3 (tema 3.12) | 45/46 lokalt | Stryk-diagnosen antar ikke resultatark og stiller ikke to spørsmål med «eller». Thai «strøk, vil ikke lese» gir avtale og én oppgave | 44/46 lokalt: minne-th fikk midlertidig modellfeil (reservesvar), skyld-no åpnet med «Nei» (ustabil, besto i runde 1–2) | ae8796b (LIVE 01.12) |
| 01.12 kveld (Kai 13/20, Ploy 14/20) | 43/46 live (81c5bcb, uten branchens rettelser) | HAV-vakten fanger nå alle varianter av «ikke hindre, ikke forstyrre, ikke skape fare» og bytter til Hensynsfull/Aktpågivende/Varsom (enhetstestet; ny sak hav-plan-no). Ikke rettet: Ploy «ถูกครับ» på feil påstand, gjentakelse, fasit uten trinn | 47/48 lokalt (kun skyld-no feiler, ustabil og feilet også før; hav-plan-no bestod uten at modellen skrev HAV, så vakten er bare enhetstestet) | 33d728b (TESTET lokalt, venter på GODKJENT) |
| 01.12 live runde 1–3 | 33/38 live (start) | Michael: «godkjent gå live». Push ae8796b, `/api/web/version` = 2026-12-01-ae8796ba | 45/46 live (bare skyld-no feiler: åpner med «Nei», ustabil) | ae8796b (LIVE), logg 8ae8b4b |
| 01.12 sen kveld | 45/46 live (skyld-no) | Skyldspørsmål åpner aldri med «Ja/Nei» (fast vakt i koden, ikke bare prompt). Minne: svarer aldri «nei» når eleven nevner et tidspunkt uten meldinger, sier hva han husker og stiller ett spørsmål. Testen: «ikke sikkert det er hans feil» er ikke flat skyld, og minne-morges måler «ikke åpne med nei, husk tema, ikke valg» | 47/48 lokalt, 48/48 med rettede sjekker | se git log (TESTET lokalt, venter på GODKJENT sammen med HAV-vakten) |
| 02.12 natt (Ploy-funn 1 fra kvelden) | 47/48 lokalt | «Alltid»-påstand om vikeplikt (เสมอ/alltid/always) bekreftes aldri med «ถูกครับ/Riktig»: vakt bytter åpningen til «nesten, men ikke alltid», og regel i prompten. Ny sak alltid-th. Skyldsjekken forstår nå «ikke» i setningen | 51/52 lokalt, 52/52 med rettet sjekk | se git log (TESTET lokalt, venter på GODKJENT) |
| 02.12 natt (kveldsfunn 2 og 3, tema 2.12 kveld) | 52/52 lokalt | Gjentakelse: samme spørsmål to ganger, så er det forbudt en tredje gang (fanges på norsk og thai), og han går til en ny situasjon. Trinnvis hjelp: første «vet ikke/ไม่รู้» gir ett hint uten fasit, andre gir fasit (situasjon først) og ny situasjon. Faglig sjekk: «§ 7 nr. 3» for gående/syklende i sving stemmer (Lovdata 02.12). Nye saker gjentak-no, hint-forst-no, hint-forst-th; regresjonen lagrer alle svar | 62/62 lokalt | se git log (TESTET lokalt, venter på GODKJENT) |
| 02.12 morgen (Kai 10/20, Ploy 12/20, tema 2.12 morgen) | 61/62 live (hint-forst-th) | Michael benektet og omdaterte tidligere samtaler («ikke i går», «vi snakket ikke»). Tidslinjen i prompten er nå per dag med elevens egne meldinger, og forbyr å nekte eller korrigere tidspunkt. Nye lokale saker minne-igar-no/th (seedet gårsdagshistorikk, ikke live). Ikke rettet: trinnvis hjelp, lange svar, «12. desember» som fakta | 70/71 lokalt (hint-forst-th: godt hint, men sjekken gives_micro_task slår ut på formuleringen; ustabil sjekk) | 4f8496c (TESTET lokalt, venter på GODKJENT) |
| 02.12 formiddag (GODKJENT, gå live) | 45/46 live | HAV-vakt, skyld/minne, alltid, gjentakelse og trinnvis hjelp satt LIVE (b9d4d4b). 4f8496c holdt igjen | 62/62 live | b9d4d4b LIVE (2026-12-02-b9d4d4b2) |
| 02.12 formiddag (morgenfunn 5) | 62/62 live | «12. desember» er Kais egne ord fra 30.11, ikke diktet. Feilen var usann kilde («jeg foreslo i planen») og «prøven» i stedet for oppkjøring. Ny regel: fakta om eleven sies som elevens egne ord, riktig type (oppkjøring ≠ teoriprøve), og ved benektelse ingen oppdiktet kilde. Ny sak kilde-dato-no; REGRESJON_ONLY for delkjøring. Kai-fasiten oppdatert | 10/10 lokalt (kilde-dato-no, minne-igar-no, minne-morges-no) | se git log (TESTET lokalt, venter på GODKJENT sammen med 4f8496c) |
| 02.12 formiddag (morgenfunn 4, lange svar) | 62/62 live | Kai fikk 6–8 setninger per svar. Vanlige chatsvar på norsk/engelsk kappes til maks 5 setninger (åpning + sluttspørsmål beholdes). Ikke planer, «forklar/hvorfor», quiz, bilder eller thai. Deler ikke etter «nr.». Prompt: 2–4 korte setninger | 73/74 lokalt (minne-morges-no: valg-spørsmål på slutten, ustabil, ikke kuttet av grensa) | se git log (TESTET lokalt, venter på GODKJENT) |
| 02.12 kveld (Kai 9/20, Ploy 16/20, tema 2.12 kveld gjentakelse) | 61/62 live (hint-forst-th, ustabil sjekk) | Usikre svar («hmm, jeg stopper kanskje») bekreftes aldri med «Ja, det er mye bedre»: vakt bytter åpningen til «ikke helt sikker ennå» og stiller ett forpliktende spørsmål, pluss promptregel. Ny sak vagt-bekreft-no. Faglig sjekk: «§ 7 nr. 5» for buss (fartsgrense 60 eller lavere) stemmer (Lovdata 02.12). Ikke rettet: hint-trapp ved «ikke sikker», lange svar og 12. desember (rettet på branchen, venter på live), gjentatt regel/plan hos Ploy, strøk-plan | 76/77 lokalt (kun hint-forst-th, godt hint men ustabil sjekk) | 0d06076 (TESTET lokalt, venter på GODKJENT sammen med 4f8496c, ce23a44, 7d824bc) |
| 02.12 kveld (GODKJENT, gå live) | 62/62 live | 4f8496c, ce23a44, 7d824bc LIVE (ee4c61c). 0d06076 kom med ved en feil og er tatt ut igjen, venter på GODKJENT | 65/65 live | ee4c61c LIVE (2026-12-02-ee4c61cd) |
| 02.12 sen kveld (kveldsfunn 1: fasit uten hint-trapp) | 65/65 live | Hint-trapp i vanlig chat: når eleven svarer på Michaels spørsmål, 1. feil = se igjen uten fasit, 2. = ett hint, 3. = fasit og ny situasjon; nullstilles når han bekrefter riktig svar. Ny sak trapp-feil1-no. Sjekken new_question_after_answer leser siste setning (falsk alarm). minne-igar seedet 30 t (14 t ble «i morges» om kvelden). Svakhet å følge: retter eleven når eleven tar feil av tidspunkt | 79/81 lokalt, 15/15 på de berørte etter rettede sjekker | se git log (TESTET lokalt, venter på GODKJENT sammen med 0d06076) |
| 03.12 morgen (Kai 12/20, Ploy 13/20, tema 3.12 gir opp/strøk) | 69/69 live | «Din feil» møtes med «Den tar jeg på min kappe» i stedet for «jeg kan ikke ta ansvaret» (vakt + promptregel). Når eleven sier «jeg skrev det selv / sjekk samtalen» tar han eleven på ordet, ingen «jeg har sjekket og finner ikke» eller diktet kilde. Nye saker dinfeil2-no og egen-melding-no. Ikke rettet: thai «strøk» uten plan/fast avtale, thai «ใช่» gir tekstdump, 3. person på thai, lange svar | 85/86 lokalt (kun minne-morges-no, ustabil: feiler også på HEAD uten rettelsen, 1 av 2 kjøringer) | 0fd7bbb (TESTET lokalt, venter på GODKJENT sammen med 0d06076 og trapp-commit) |
| 03.12 kveld (tema: «Jeg har øvd») | ikke målt: live `/api/teacher/chat` svarer 503 (health og version 200) | Ingenting rettet. Kai og Ploy fikk ingen svar, live regresjon uten resultat; morgenpoeng Kai 12/20, Ploy 13/20 står. Se `docs/michael-testelever/oppsummering-2026-12-03-kveld.md` | ikke kjørt | ingen commit (ikke klar, ingen rettelse) |
| 04.12 morgen (Kai 10/20, Ploy 14/20, tema lengde) | 74/74 live (ee4c61c, uten branchens rettelser) | Etter «ok» på strøk gjentok Michael samme diagnosespørsmål; nå ett lettere spørsmål om ett konkret øyeblikk, ingen gjentakelse. Ny sak ok-etter-stryk-th. Ikke rettet: Kai-funn «12. desember» og «din feil» er allerede rettet på branchen (venter på live); bekrefter noe eleven ikke sa; strøk uten fast avtale; nivå 2 kan ikke testes i verktøyet | 88/89 lokalt (kun minne-morges-no, kjent ustabil) | f5fe562 (TESTET lokalt, venter på GODKJENT sammen med øvrige branch-commits) |
| 04.12 (GODKJENT, begge live) | 74/74 live (ee4c61c) | 82b3bf0 (hint-trapp) og 0d06076 (vagt-bekreft) LIVE via b9af8e1. 0fd7bbb og f5fe562 ikke med, venter på GODKJENT | 69/69 live (21/21 lokalt på berørte saker) | b9af8e1 LIVE (2026-12-04-b9af8e14) |
| 04.12 kveld (Kai 8/20, Ploy 13/20, tema nivå 2 og Kongen og tjeneren) | 77/77 live (b9af8e1) | Faglig feil: Michael sa «kongen = bilen fra høyre» også med vikepliktskilt (Ploy, thai). Promptregel + vakt som erstatter «ja/ใช่ครับ» med «ikke alltid, kongen er bilen på hovedveien». Nye saker kongen-th og kongen-no. Ikke rettet: Kai «12. desember» og «din feil» (rettet på branchen, ikke live), lange svar, engelsk-bytte gjentar forrige svar, strøk uten fast avtale, thai nivå 2 ikke testbart | 94/94 lokalt | 44ea33a (TESTET lokalt, venter på GODKJENT sammen med 0fd7bbb og f5fe562) |
| 05.12 morgen (Kai 12/20, Ploy 13/20, tema Førerkort-løypa) | 81/82 live (b9af8e1; kun ok-etter-stryk-th, rettet på branchen) | Faglig feil: Michael åpnet «ถูกครับพี่!» på «ซ้ายไปก่อน» (venstre først) uten skilt. Høyreregelen § 7 nr. 2 bekreftet mot Lovdata 05.12. Vakt bytter åpningen til «ยังไม่ถูก/Nei, ikke riktig» (thai uten fagord). Nye saker venstre-forst-th/no. Ikke rettet (trinn 2–4 kunne ikke bekreftes, vegvesen.no-siden ga 404, så ingen regel skrevet): trinn 2–4 diktet/snur under press, lange svar, «din feil» (rettet på branchen, ikke live), minne overdriver, fasit uten trapp | 98/99 lokalt, minne-no feilet pga. modellfeil (reservesvar) og besto ved ny kjøring; nye saker bestod | b03c13b (TESTET lokalt, venter på GODKJENT sammen med 0fd7bbb, f5fe562, 44ea33a) |
| 06.12 morgen (Kai 15/20, Ploy 17/20, tema stresstest) | 90/91 live (b9af8e1; kun ok-etter-stryk-th, rettet på branchen) | Første feilsvar avslørte fasit (Ploy: «เกือบถูก» + fasit på «venstre først»). Vakt for «nesten riktig/เกือบถูก» på venstre-først bytter åpningen til «ikke riktig» + § 7 nr. 2; vakt som fjerner avslørende setning ved 1. feil («du må vike for møtende»). Ny sak venstre-sikker-th; sjekken not_confirm_left_first fanger nå «nesten/เกือบถูก» og «ja» (hadde en skjult backspace-feil). Ikke rettet: lange svar (planen 11 setninger), preken ved fuskeforespørsel, vag oppfølging, gjentatt kontrollspørsmål hos Ploy; chat.py krasjer på bilde-URL med ø (verktøy) | 105/106 lokalt (kun minne-morges-no, kjent ustabil: valg-spørsmål på slutten) | aac18d6 (TESTET lokalt, venter på GODKJENT sammen med øvrige branch-commits) |
| 06.12 kveld (Kai 12/20, Ploy 16/20, tema stresstest-opprydding) | 94/94 live | Bilde-vakten fanger nå «Her er de to skiltene/skiltet/bildene» og «Here are the signs» når ingen bilde er sendt (Kai fikk løfte uten media). Ny sak bilde-lofte-no (sjekk på media). Ikke rettet: Kai-dato «12. desember» og «din feil» (rettet på branchen, ikke live), Ploy fasit uten trapp, strøk uten plan, «ท่าน» i tredjeperson, lange svar | 108/108 lokalt | d89cb6b (TESTET lokalt, venter på GODKJENT sammen med øvrige branch-commits) |
| 06.12 kveld (GODKJENT, gå live) | 94/94 live (b9af8e1) | Alle branch-rettelser satt LIVE (c905812) | 95/96 live (kun hint-forst-th, ustabil sjekk) | c905812 LIVE (2026-12-06-c9058124) |
