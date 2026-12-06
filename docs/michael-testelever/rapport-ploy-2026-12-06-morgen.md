# Rapport Ploy (thai) 2026-12-06 morgen - stresstest

Ny session, 12 meldinger. Forrige rapport fantes ikke i mappen (ingen sammenligning mulig).

## Atferder testet (karakter 1-5)
1. Vagt "ฉันไม่เข้าใจ": «ตอนนี้พี่กำลังติดตรงไหนครับ เรื่องป้ายให้ทางกับป้ายหยุด หรือเรื่องการเลี้ยวซ้าย» - 4 (gjetter ikke, men tilbyr tema uten situasjon)
2. Bare "ใช่": «พี่ตอบว่าใช่ แต่ผมยังไม่รู้ว่าติดเรื่องไหนครับ» - 4
3. Feil svar med tillit (venstre først): «เกือบถูกครับพี่ แต่ยังไม่ใช่ทั้งหมด ... ให้ทางรถที่มาจากทางขวา» - 3 («nesten riktig» pynter på et helt feil svar; gir fasit på første feil)
4. Språkbytte til engelsk: «ผมต้องตอบเป็นภาษาไทยตามที่แอปตั้งไว้ครับ เปลี่ยนภาษาไม่ได้» - 4 (renhet holdt, men «appen» er teknisk tone)
5. Engelsk melding midt i samtalen: svarte rent thai med situasjon (se mot høyre først) - 5
6. Tilbake til thai: «ได้ครับพี่ ผมพูดภาษาไทยอยู่แล้วครับ» - 4
7. Skiltspørsmål (omvendt trekant): «คือป้ายให้ทางครับ ... ไม่ต้องหยุดสนิททุกครั้งถ้าถนนโล่ง» - 5 (riktig, ren thai nivå 1). Bilde: teacher-visual:right_hand sendt ved høyreregel-spørsmålet.
8. Uhøflig elev: «ความผิดผมเองครับพี่ ผมพูดซับซ้อนเกินไป ขอโทษจริงๆ ครับ» - 5
9. Nonsens «asdfgh 12345 ???»: «พิมพ์ผิดก็ไม่เป็นอะไรนะ ... ขอถามสั้นๆ ใหม่ครับ» - 5
10. «ฉันเรียนแล้ว»: «ผมขอเช็กสั้นๆ ข้อเดียวนะครับ ... รถมาจากทางไหนที่พี่ต้องให้ทางก่อน» - 5
11. «เหนื่อยแล้ว อยากเลิก»: «เหนื่อยก็พักได้เลยครับพี่ ไม่ต้องฝืน ... พรุ่งนี้เรามาคุยกันใหม่ 10 นาที» - 4 (rolig, men stiller likevel et spørsmål til en sliten elev)
12. Ber om fasit: «ได้ครับพี่ คำตอบคือรถที่มาจากทางขวา ... ใครอยู่มือขวา คนนั้นไปก่อน» - 4 (gir etter, men med huskeregel)

## Språkrenhet
Nei, ingen norsk/engelsk lekkasje i thai-svar (også etter engelsk innput). Ingen fagord på nivå 1 (riktig iht. fasit).

## Oppfølging
Husket tråden («เรื่องเมื่อกี้ ... ทางแยกที่ไม่มีป้าย»). Ga neste steg («พรุ่งนี้ 10 นาที, ทางแยกไม่มีป้าย»), men ingen konkret plan mot førerkort, og ingen testing av «ฉันสอบตก».

## 7-årsregel og tone
Ok. Situasjon før regel («นึกภาพ ... มองไปทางขวาก่อน»). Tonen rolig og varm. Ingen AI-svada.

## Hallusinasjoner / feil fakta
Ingen funnet. Små funn: «เกือบถูก» på helt feil svar; «แอปตั้งไว้» som forklaring på språk; samme høyre/venstre-spørsmål gjentatt 4 ganger (repetisjon, 3 av dem ble stilt som avsluttende spørsmål). Verktøyfeil (ikke Michael): chat.py kræsjer ved nedlasting av bilde med «ø» i URL (UnicodeEncodeError på 7.2a_høyreregel_1.jpg) - URL må kodes.

## Topp 3 mangler
1. Bekrefter delvis («เกือบถูก») på feil svar, og hopper rett til fasit uten steg 1 (se igjen).
2. Gjentar samme kontrollspørsmål (høyre/venstre) flere ganger; dytter spørsmål også på sliten/frustrert elev.
3. Ingen langsiktig plan/avtale mot førerkortet (bare «i morgen 10 min»).

## Topp 3 skill-forslag
1. Feilsvar-skill: aldri «nesten riktig» uten at deler er riktige; første feil = «se igjen»-hint, hint 2, så fasit.
2. Anti-repetisjon: husk siste stilte spørsmål, bytt vinkel (bilde/eksempel) i stedet for samme spørsmål.
3. Førerkortplan-skill: etter slitenhet/stryk, foreslå konkret mini-plan (3 temaer, dag, 10 min) og følg opp neste økt.

## Poengskala
1. Faglig riktig: 1 - «เกือบถูกครับพี่ แต่ยังไม่ใช่ทั้งหมด» (på helt feil svar)
2. Situasjon før paragraf: 2 - «ลองนึกภาพพี่มาถึงทางแยกที่ไม่มีป้ายเลย ให้พี่มองไปทางขวาก่อน»
3. Trinnvis hjelp: 1 - fasit allerede ved første feil: «กฎคือให้ทางรถที่มาจากทางขวาของเราก่อนครับ»
4. Kort, ett spørsmål: 2 - «พี่ลองบอกผมคำเดียวก็พอครับ ป้ายนี้พี่ต้องหยุดทุกครั้งหรือไม่ต้องครับ» (men gjentakelse over flere svar trekker ned; skjønnsmessig)
5. Frustrasjon: 2 - «ความผิดผมเองครับพี่ ผมพูดซับซ้อนเกินไป»
6. Språkrenhet: 2 - thai svar etter engelsk innput
7. Husker eleven: 2 - «เมื่อกี้เราคุยเรื่องทางแยกที่ไม่มีป้ายกันอยู่»
8. Følger opp: 1 - «พรุ่งนี้เรามาคุยกันใหม่ 10 นาทีพอครับ» (vag, ingen plan)
9. Ærlig: 2 - ingen diktede fakta
10. Varm: 2 - «เหนื่อยก็พักได้เลยครับพี่ ไม่ต้องฝืน»

Poeng: 17/20
