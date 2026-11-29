# Plan: 2000 spørsmål i en vanskelighetstrapp

Utkast 2026-11-24. Michael avgjør tall, grenser og navn. 2000 med bilde er et mål, ikke et faktum. Faktisk tall hentes alltid fra admin (2026-11-24: 1447 totalt, 1237 med bilde).

## Idé

Eleven går gjennom tester som blir gradvis vanskeligere, fra enkleste til vanskeligste. De 2000 spørsmålene fordeles på trinn, slik at hvert trinn har nok spørsmål til flere unike tester. Du lager flere enn 2000 senere, og trappen skal tåle at det kommer til flere.

## Hva som finnes i koden i dag

- Spørsmål har feltet `difficulty` med verdiene `easy`, `medium` og `hard` (standard `medium`), og `GET /questions` kan filtrere på det (`server.py:1039`).
- Den adaptive utvelgeren bruker allerede `hard` og `medium` (`server.py:1094-1126`).
- **UKJENT:** hvordan de 1447 eksisterende spørsmålene er fordelt på easy, medium og hard. Det må Anti telle (kun lesing) før vi vet hvor hullene er.

## Forslag: fem trinn

Lagres i den eksisterende `difficulty` slik: Trinn 1–2 = `easy`, Trinn 3 = `medium`, Trinn 4–5 = `hard`. Skillet mellom trinnene innenfor samme verdi lagres i et valgfritt felt `level` (1–5) kun på nye utkast. Å legge til feltet er Antis avgjørelse, siden det gjelder databasen.

| Trinn | Navn (forslag) | Hva spørsmålet tester | Eksempel |
|---|---|---|---|
| 1 | Grunnen | Én regel eller ett skilt, gjenkjenning | «Hva betyr dette skiltet?» |
| 2 | Øvd | Én regel brukt i en enkel situasjon | Vikeplikt i et enkelt kryss |
| 3 | Sammensatt | To regler samtidig | Forkjørsvei og fartsgrense |
| 4 | Vanskelig | Situasjon med forstyrrende detaljer eller unntak | Kryss med flere biler og skilt |
| 5 | Vanskeligst | Kjente fellespørsmål, lange kjeder av vikeplikt | Rundkjøring med to felt og blinklys |

Hvert spørsmål får samme kvalitetskrav som i dag: godkjent bilde, fire svar på norsk, thai og engelsk, korrekt fasit, og språkisolasjon.

## Foreslått fordeling av 2000 (utkast)

| Trinn | Andel | Spørsmål |
|---|---|---|
| 1 Grunnen | 20 % | 400 |
| 2 Øvd | 25 % | 500 |
| 3 Sammensatt | 25 % | 500 |
| 4 Vanskelig | 20 % | 400 |
| 5 Vanskeligst | 10 % | 200 |

Hver av de fem kategoriene (safety, traffic signs, situations, road rules, driving conditions) bør ha spørsmål på alle trinn. Trafikkskilt blir naturlig tyngst på trinn 1–2, og situasjoner på trinn 4–5.

## Testene

- **Trinntest:** 30 spørsmål fra ett trinn. Du bestemmer bestått-grensen. Bestått låser opp neste trinn.
- **Blandet test:** 30 spørsmål fra to naboer (for eksempel trinn 2 og 3).
- **Eksamensmodus:** 45 spørsmål som speiler fordelingen over, uten fasit underveis. Bestått-grense og tid avgjør du.
- **Svakhetstrening:** Gjør feil svar til nye spørsmål på samme tema og trinn, slik at spaced repetition kan bygges på det senere.

## Hva som lages i dag

1. Anti teller (kun lesing): hvor mange eksisterende spørsmål som er easy, medium og hard per kategori, og hvor mange av K- og L-pakkene som allerede finnes i databasen.
2. Fra tellingen finner vi hullene per trinn og kategori.
3. Claude lager nye spørsmål på norsk, thai og engelsk for de tomme rutene, ett trinn og én kategori om gangen. Hvert spørsmål merkes med forslag til trinn.
4. Gemini 1 kontrollerer fakta og lov. Gemini 2 kontrollerer thai, språkisolasjon og fasitbokstav. Anti gjør teknisk kontroll.
5. Michael godkjenner bilde og spørsmål sammen, og tar stikkprøver på trinn.
6. Etter ditt GODKJENT lastes de opp som skjulte utkast (`active=false`, `draft=true`), som i dag. Ingenting publiseres uten kontroll i Admin.

## Regler som ligger fast

- Ingen gjetting på kobling mellom spørsmål og bilde.
- Ingen produksjonsimport uten dry-run.
- Ingen lokale `D:\`-stier i databasen.
- Fasit og tekst endres bare med dokumentert grunn.
- Kundetilgangsknappen i Admin røres ikke.

## Det jeg ikke vet

- Om dagens easy/medium/hard er satt konsekvent. Mange spørsmål kan ha standardverdien `medium` bare fordi ingen har valgt.
- Hvor mange nye spørsmål det faktisk trengs i dag. Det avgjøres av tellingen i punkt 1.
- Om trappen skal være låst (må bestå for å gå videre) eller bare en anbefalt rekkefølge. Det avgjør du.
