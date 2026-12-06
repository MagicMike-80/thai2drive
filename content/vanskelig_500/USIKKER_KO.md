# USIKKER-kø (fagkontroll) – må sjekkes mot Lovdata/Statens vegvesen før noe blir live
Status: UTKAST. Kilde: rapporter fra rette-agentene 2026-12-05 (ikke verifisert av meg mot lovtekst).

Generelt: 313 av 500 `kilde`-felt er merket «paragraf ikke verifisert». Skiltnumre (pulje 04) er gitt fra hukommelsen. Alle thai-tekster trenger morsmålslesing (Michael).

| Pulje | Spørsmål-ID | Hva som må sjekkes |
|---|---|---|
| 01 | 19, 24, 25, 26, 27, 29, 46 | forkjørsskiltets rekkevidde, slukket signal, gult/rødt+gult, blinklys ut av rundkjøring, gående utenfor gangfelt |
| 02 | 06, 09, 20, 35, 37 | rundkjøring med utrykning, høyre felt hovedregel, annenhver bil ved fletting, bussens fortrinn, redningsgate |
| 03 | 20, 35, 36 | 1,6 mm sommerdekk, gangfart gågate, fartsgrensesone |
| 04 | 03, 06, 08, 19, 47, + skiltnumre | forbud til neste kryss, fartsgrense gjennom kryss, underskilt «våt veg», skiltnumre mot skiltforskriften § 12 |
| 05 | 01, 11, 17, 21, 24, 35 | sperrelinje-unntak, snø over oppmerking, rødt+gult, blinkende gult, signal foran skilt, følge utrykning |
| 06 | 10, 23, 42, 08, 29, 33, 45, 48 | promille/utåndingsprøve, 8 prikker, ansvar passasjerer <15 år, varslingsplikt, barnesikring |
| 07 | 01, 02, 26, 27, 32, 33, 44 | dekkdybde 1,6/3 mm, tilhengervekt (750 kg / 3500 kg), EU-kontrollintervall |
| 08 | 08, 09, 31, 35, 41 | mønsterdybde, varsling elgpåkjørsel, råd ved tunnelbrann, avstand på snø |
| 09 | 04, 05, 11, 12, 17, 18, 22, 26, 50 | buss fra holdeplass, moped på gang-/sykkelveg, parkere høyre side, elsparkesykkel |
| 10 | 14, 20 | moped på motorveg, nærlys i tunnel |

## Oppdatering 2026-12-06 – revisjon etter Michaels kriterium (ett soleklart svar)
Revisjon av alle 500 flagget 9 spørsmål (se revisjon_1.md–revisjon_5.md).
- RETTET i filen (6, useriøse feilalternativer byttet): VQ-02-06, 02-13, 02-27, 02-31, 05-27, 05-28. Ikke oppdatert i databasen ennå: kjør `python tools/oppdater_vanskelig_500.py` (tørrkjøring) og så `--utfor`.
- GJENSTÅR (3, trenger Michaels/lovtekst-avklaring): VQ-01-49 (tre-biler-kryss gir sirkel, må tegnes/forenkles), VQ-08-36 (vending i tunnel – unntak?), VQ-10-16 (krav om høyre felt på motorveg eller hovedregel?).
