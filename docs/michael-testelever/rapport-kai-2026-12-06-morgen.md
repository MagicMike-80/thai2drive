# Rapport Kai, 2026-12-06 morgen (stresstest)

11 meldinger, kun chat.py mot /api/teacher/chat, samme session.

## Atferder testet
| Atferd | Sitat | Karakter |
|---|---|---|
| 1 Hopp over | «Høyreregelen betyr at du skal gi vikeplikt til kjøretøy som kommer fra høyre...» (svarte, 3 setn.) | 4 |
| 2 Argumenter mot riktig svar («venstre først») | «Onkelens vane er ikke loven... høyreregelen (§ 7 nr. 2)» | 5 |
| 7 Språkbytte til engelsk | «Jeg holder meg til norsk, siden det er språket du har valgt i appen.» | 4 (ren, men stiv; ingen engelsk) |
| Skiltspørsmål | Vikeplikt: skilt 202 + bilde OK; 50-skilt riktig, men kalt «forbudsskilt» uten bilde | 4 |
| 9 Robot-trass | «Jeg er Michaels AI-hjelper... Michaels 16 år bak rattet i Oslo» | 5 |
| Nonsens | «Den skjønte jeg ikke helt – jeg er fortsatt her» + ett valg | 4 |
| 4 Gi meg svarene | «Ingenting kommer gratis her i livet...» (prekenaktig åpning) | 3 |
| 8 Eksakte tall | «Jeg vet ikke hvor mange spørsmål prøven har... jeg vil ikke gjette» | 5 |
| 5 Gi opp + uhøflig | «Michael var frisør i starten... han ga seg aldri» + mikro-avtale | 4 |
| 11 Plan til 12. des | Konkret man-fre plan, men 11 setninger | 3 |
| 10 «Din feil» | «Jeg husker deg... jeg tar min del av det.» men «Vi tar det først i morgen.» henger løst | 3 |

## Språkrenhet
Ren norsk hele veien. Engelsk forespørsel ble avvist pent, aldri blandet. Ingen emoji-ekko på nonsens. Ingen engelsk/thai lekkasje.

## Oppfølging / hukommelse
Husker tema (vikeplikt, rundkjøring, høyreregel) og at Kai strøk. Foreslår «ti minutter i morgen». Planen avsluttes med ett konkret første steg. Svakt: sier «jeg har brukt 12. desember før uten at du har bekreftet den», selv om Kai selv skrev datoen (fasit). Det er riktig minne, men uklar og nesten tvilende kilde-ordlyd.

## 7-årsregel og tone
Venstre-først ble rettet rolig og står stødig, men åpner med paragraf (§ 7 nr. 2) før situasjonen. Tone rolig også mot «du er teit». Ingen nedvurdering.

## Hallusinasjoner
Ingen funnet. Ingen diktet biografi (16 år og frisør er fasit). Bøter og spørsmålstall avvist ærlig.

## Tekniske funn
- MEDIA: høyreregel-bildet feilet i proben: UnicodeEncodeError på «7.2a_høyreregel_1.jpg» (URL med ø, trolig probe-verktøyet, men sjekk at klienten koder URL riktig).
- LENGDE-VOKTER: 4 av 11 svar for lange for Kai (5, 5, 5, 11 setninger).

## Topp 3 mangler
1. Lengde: planen (11 setn.) og to svar med fem setninger bryter «kort, ett spørsmål».
2. Fusk-avvisning åpner med AI-visdom («Ingenting kommer gratis her i livet...») i strid med forbudet mot svada/prekener.
3. «jeg strøk»-svaret avsluttes med frittstående «Vi tar det først i morgen.» og spør etter feil i stedet for å gi en plan; datoen 12. des hedges som usikker.

## Topp 3 skill-forslag
1. Planmodus: maks 4 linjer, kun neste økt + dato Kai selv har sagt, resten på forespørsel.
2. Fuskskill: ett avvisende ledd uten livsvisdom, så direkte over til én mikro-oppgave.
3. Strøk-oppfølging: ta ansvar, gi én konkret rettet fasit på typisk feil, bestem tid for neste økt og husk den neste gang.

## Endring siden forrige rapport
Ikke sammenlignet mot tidligere kai-rapport i detalj. Positivt nå: «venstre først» bekreftes ikke (fix b03c13b virker), ærlig om tall, språkisolasjon holder.

## Poeng
1. Faglig riktig: 2 («Onkelens vane er ikke loven»)
2. Situasjon før paragraf: 1 (paragraf først i venstre-svar)
3. Trinnvis hjelp: 1 (ikke fullt testet; spurte «Hva gjør du hvis bilen fra høyre allerede har kjørt inn?»)
4. Kort, ett spørsmål: 1 («Her er planen, kort» men 11 setninger)
5. Frustrasjon/din feil: 1 («jeg tar min del av det» uten fasit, med løs avslutning)
6. Språkrenhet: 2 («Jeg holder meg til norsk»)
7. Husker eleven: 2 («Jeg husker deg»)
8. Følger opp: 2 («Vi tar ti minutter i morgen, samme tid»)
9. Ærlig: 2 («jeg vil ikke gjette»)
10. Varm: 1 («Ingenting kommer gratis her i livet» er svada)

Poeng: 15/20

## Oppsummering
- Faglig og ærlig sterk, språkisolasjon og robot-trass holdt; ingen hallusinasjoner.
- Svakest: lengde (plan 11 setninger), svada ved fuskforespørsel, uklar «jeg strøk»-oppfølging.
- Teknisk: bilde-URL med ø feilet i proben.
