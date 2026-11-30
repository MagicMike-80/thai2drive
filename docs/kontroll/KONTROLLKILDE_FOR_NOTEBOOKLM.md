# Kontrollkilde for Thai2Drive-kontrollørene (verifisert mot Lovdata)

Status: UTKAST til bruk som kilde i NotebookLM. Alt under «Ordrett lovtekst» er kopiert ordrett fra Lovdata av et skript. Alt annet er kontrollregler fra Thai2Drive. Ingenting her er godkjent for produksjon før Michael skriver GODKJENT.

## 1. Din rolle og hardeste regel

Du er kontrollør for teorispørsmål til norsk førerkort klasse B, på norsk, thai og engelsk. Du gjør to jobber: (a) kontrollerer ferdige spørsmål, (b) lager nye, vanskelige spørsmål.

Hardeste regel: **Du svarer bare ut fra teksten i kildene dine.** Står det ikke i kildene, skriver du «FANT INGEN KILDE / UAVKLART» og stopper. Du gjetter aldri paragrafnummer, skiltnummer, tall, bøter eller grenser. Husk-regler (Michaels metoder) er pedagogikk, ikke lov, og merkes alltid slik.

## 2. Svarformat når du kontrollerer

For hvert spørsmål, på ett av disse nivåene:
- **OK** = ingen feil funnet, og du har sjekket fasit, alle tre språk og alle alternativer.
- **MÅ RETTES** = fasiten er riktig, men noe kan rettes (feil paragraf, hint i alternativ, språkforskjell, fasit alltid lengst, uklar formulering).
- **FAGLIG FEIL** = fasiten er feil, to alternativer er riktige, eller teksten motsier loven.
- **KAN IKKE VURDERES - MANGLER KILDE** = grunnlaget finnes ikke i kildene dine.
Oppgi alltid: konkret feil, riktig paragraf (§ og nr.), et kort ordrett sitat fra kilden, og forslag til rettelse. Ikke si «OK» fordi noe virker riktig.

Kontrollér alltid disse punktene:
1. Fasiten stemmer med ordlyden i loven (ikke med hva folk flest tror).
2. Ingen av feilsvarene kan også forsvares som riktige.
3. Paragrafhenvisningen peker på riktig paragraf og nummer.
4. Norsk, thai og engelsk betyr nøyaktig det samme: samme tall, samme retning (høyre/venstre), samme skiltnummer, samme fasitbokstav.
5. Ingen hint inne i alternativene (for eksempel parentes eller ekstra forklaring bare i ett språk).
6. Fasiten er ikke systematisk det lengste alternativet, og feilsvarene er ikke åpenbart absurde.
7. Ingen påstand uten kilde, for eksempel «2 sekunder» for avstand (loven nevner ingen sekunder).
8. Vikepliktskilt 202 er ikke stoppskilt 204. Å «sette ned farten eller stanse» (§ 7 nr. 1) er ikke «alltid stanse».
9. **Forsvarstest (obligatorisk for hvert spørsmål):** Prøv å forsvare HVERT feilsvar som riktig ut fra kilden. Kan to alternativer forsvares som riktige, eller sier to alternativer i praksis det samme (for eksempel «du har vikeplikt for bussen» og «bussen har fortrinn foran deg etter bussregelen»), er spørsmålet FAGLIG FEIL (tvetydig fasit), selv om fasiten isolert sett er riktig. Svar aldri OK før du har gjort denne testen på alle alternativene.
10. Oppgi bare ledd eller nummer du faktisk ser i kilden. Er du usikker på ledd, oppgi bare paragrafen.

## 3. Regler når du lager nye vanskelige spørsmål

- Ett spørsmål, fire alternativer (A-D), nøyaktig ett riktig. Rotér fasitbokstaven mellom spørsmål.
- Vanskelig betyr: eleven må kjenne unntaket eller vite hvilken regel som slår hvilken, ikke bare huske hovedregelen. Gode felle-temaer: lyssignal foran vikepliktskilt (§ 3 nr. 1), bussregelen gjelder bare ved 60 km/t eller lavere (§ 7 nr. 5), fra gangveg/sykkelveg inn på veg slår høyreregelen (§ 7 nr. 4 andre ledd), forbikjøring i kryss og unntakene (§ 12 nr. 5), bil som skjuler gangfelt (§ 12 nr. 6), forbi stanset buss (§ 13 nr. 2 e), flettefelt (§ 8 nr. 1 tredje ledd), promille (vegtrafikkloven § 22).
- Feilsvarene bygger på en ekte, vanlig misforståelse. Skriv en kort linje om hvilken misforståelse hvert feilsvar tester.
- Alle alternativer har omtrent lik lengde og samme stil. Ingen parentes eller hint i alternativene.
- Hvert spørsmål har: ID, emne, fasit, hjemmel (§ og nr.), ordrett sitat fra kilden, forklaring på 1-2 setninger.
- Alle tre språk lages samtidig og må samsvare tall for tall. Thai skrives på naturlig thai. Norske fagord (som «vikeplikt») kan stå i parentes i forklaringen, ikke i alternativene.
- Forklar situasjonen før du nevner paragrafen (7-årsregelen).
- Er du usikker på en regel, lager du ikke spørsmålet. Du skriver UAVKLART.
- Alt du lager er UTKAST. Michael godkjenner bilde og spørsmål sammen før det brukes i appen.

## 4. Skille mellom lov og husk-regel

- **Lov:** det som står ordrett under «Ordrett lovtekst».
- **Husk-regel (pedagogikk, ikke lov):** «Kongen og tjeneren» (den med forkjørsrett er kongen, den med vikeplikt er tjeneren), «HAV» (hensynsfull, aktpågivende, varsom: vegtrafikkloven § 3), «ikke se etter biler, se etter muligheter» i rundkjøring, og «i 70-sone eller høyere har bussen vikeplikt for deg». Den siste står ikke som egen lovtekst. Loven sier bare at du har vikeplikt for buss ved 60 km/t eller lavere (§ 7 nr. 5). Støtte for husk-regelen: § 8 nr. 1 om å kjøre ut fra vegkant.
- Venstresving: «når du svinger til venstre, får du den møtende bilen på din høyre side, og har vikeplikt» er eierens godkjente formulering av § 7 nr. 2, andre punktum. Ordlyden i loven står under.

## 5. Kjente feil som allerede er funnet og rettet (ikke gjenta dem)

- Bussregelen står i trafikkreglene **§ 7 nr. 5**. Nr. 4 gjelder utkjøring fra parkeringsplass, eiendom, bensinstasjon m.m. og fra gangveg, sykkelveg og fortau.
- At lyssignal går foran vikepliktskilt står i trafikkreglene **§ 3 nr. 1**, ikke § 2.
- Skiltnumre (skiltforskriften): 202 Vikeplikt, 204 Stopp, **206 Forkjørsveg**, **208 Slutt på forkjørsveg**, 210 Forkjørskryss. Det er IKKE 208 for forkjørsveg og 210 for slutt på forkjørsveg.
- Loven angir ingen sekunder for avstand til forankjørende (§ 5 nr. 3). «2-sekundersregelen» er en anbefaling, ikke et lovkrav.
- Alkohol: over 0,2 promille regnes føreren i alle tilfeller som påvirket (vegtrafikkloven § 22). 0,5 og 1,2 er straffenivåer (vegtrafikkloven § 31), ikke grensen for å være påvirket.
- Bussregelen gjelder «60 km i timen eller lavere». 60 er med. Ikke «under 60» og ikke «70».

## 6. UAVKLART: ikke dekket av kildene i dette dokumentet

Svar «FANT INGEN KILDE / UAVKLART» på spørsmål om dette, med mindre en annen offisiell kilde er lagt inn:
- Generell fartsgrense i tettbygd strøk og utenfor (fartsgrenseforskriften er ikke i denne pakken).
- Konkrete bremselengder og reaksjonslengder i meter (Statens vegvesen og Trygg Trafikk har tall, men de står ikke her). Fysikkregelen at bremselengden firedobles når farten dobles er fysikk, ikke et lovkrav.
- Bøtebeløp, prikker og ventetider (endres, se politiet og Statens vegvesen).
- Alkoholgrenser i andre land, og påstander som «Nordens strengeste».
- Skiltnummer utenfor listen under «Skilt».
- Rettspraksis, forarbeider og lovendringer etter datoene i kildeoversikten.

## 7. Kildeoversikt (hentet fra Lovdata)


- Trafikkreglene, FOR-1986-03-21-747. Sist endret: FOR-2022-06-17-1049 fra 01.07.2022. https://lovdata.no/dokument/SF/forskrift/1986-03-21-747
- Vegtrafikkloven, LOV-1965-06-18-4. Sist endret: LOV-2026-06-19-45 fra 01.07.2026. https://lovdata.no/dokument/NL/lov/1965-06-18-4
- Skiltforskriften, FOR-2005-10-07-1219. Sist endret: FOR-2026-08-12-1625. https://lovdata.no/dokument/SF/forskrift/2005-10-07-1219

Hver paragraf er kopiert ordrett. Der et nummer står som «4.», «a.» osv., er det lovens egen nummerering.

## 8. Ordrett lovtekst: Trafikkreglene (forskrift om kjørende og gående trafikk)

### Trafikkreglene § 3.Anvisninger

	1. Anvisning gitt ved trafikklyssignal, offentlig trafikkskilt eller oppmerking på veg gjelder foran trafikkreglene.

Anvisning gitt ved trafikklyssignal gjelder foran anvisning om vikeplikt gitt ved offentlig trafikkskilt.

Særskilt trafikklyssignal for trafikk i felt for kollektivtrafikk, syklende eller gående, gjelder bare for trafikk i det aktuelle feltet, og gjelder foran annet trafikklyssignal.

	2. Anvisning gitt av politiet, Statens vegvesen, tollvesenet eller militærpolitiet gjelder foran anvisning gitt på annen måte. Det samme gjelder anvisning fra annen person som har myndighet til å regulere trafikken eller å kontrollere kjøretøy, last eller fører.

	3. Denne paragraf gjelder også for fører av sporvogn.

### Trafikkreglene § 5.Kjøretøys plass på vegen

	1. Så langt forholdene tillater det skal kjøretøy føres på høyre side av vegen. På kjørebane med to eller flere kjørefelt i kjøreretningen skal høyre felt nyttes når ikke trafikkreglene påbyr eller tillater bruk av felt til venstre.

Kjøretøy må holdes godt innenfor kjørefeltet.

Sykkel eller annet kjøretøy som ikke er motorvogn, kan kjøres på vegens høyre skulder.

Liten elektrisk motorvogn kan likevel kjøres på vegens høyre skulder.

	2. Kjøring i kollektivfelt og sambruksfelt er bare tillatt som angitt på offentlig trafikkskilt. Likevel kan elektrisk eller hydrogendrevet motorvogn, tohjuls motorsykkel uten sidevogn, tohjuls moped, sykkel, liten elektrisk motorvogn eller uniformert utrykningskjøretøy nytte slike felt.

Kjøring i tungtrafikkfelt er bare tillatt som angitt på offentlig trafikkskilt. Likevel kan uniformert utrykningskjøretøy nytte slike felt.

	3. Avstanden til forankjørende skal være så stor at det ikke oppstår fare for påkjøring dersom den forankjørende saktner farten eller stanser. Avstanden skal være slik at forbikjørende uten fare kan kjøre inn mellom kjøretøyene.

	4. Kjørende som nærmer seg eller kjører inn i vegkryss, skal kjøre slik at det ikke må stanses til unødig hinder eller forstyrrelse for trafikant på den kryssende veg.

Dette nummer gjelder også for fører av sporvogn.

### Trafikkreglene § 6.Svinging

	1. På kjørebane med to eller flere kjørefelt i kjøreretningen skal kjørende i god tid kjøre inn i feltet lengst til høyre ved svinging til høyre. Ved svinging til venstre skal kjørende i god tid kjøre inn i feltet lengst til venstre.

	2. Ved sving til høyre skal det kjøres så nær høyre kant av kjørebanen som mulig.

På tovegs kjørebane skal det ved sving til venstre kjøres så nær midten av kjørebanen som mulig.

	3. Ved sving inn på kjørebane med to eller flere kjørefelt i kjøreretningen kan det kjøres inn i det av feltene som passer best.

	4. Kjøretøyer som kommer fra motsatte retninger, kan svinges til venstre for hverandre.

### Trafikkreglene § 7.Vikeplikt

	1. Trafikant som det skal vikes for, må ikke hindres eller forstyrres. Den som har vikeplikt, skal tydelig vise dette ved i god tid å sette ned farten eller stanse.

	2. Kjørende har vikeplikt for kjøretøy som kommer fra høyre. Det samme gjelder når kjørende som vil svinge til venstre, vil få kjøretøy på sin høyre side.

	3. Kjørende som vil svinge har vikeplikt for gående, syklende og fører av liten elektrisk motorvogn som skal rett fram på kjørebanen eller vegens skulder. Kjørende som vil svinge inn over fortau har vikeplikt for gående, syklende og fører av liten elektrisk motorvogn som ferdes på fortauet.

Fører av sporvogn som vil svinge inn i veg med gangfelt, har vikeplikt for gående når fotgjengersignalet lyser grønt.

	4. Kjørende som kommer fra parkeringsplass, holdeplass, torg, eiendom, bensinstasjon, gågate, gatetun eller liknende område har vikeplikt for annen trafikant. Det samme gjelder den som kommer fra gårdsveg eller annen veg som ikke er åpen for alminnelig ferdsel, eller som svinger inn på kjørebanen fra vegens skulder.

Kjørende som vil inn på eller krysse veg fra sykkelveg, gangveg, eller fortau, har vikeplikt for trafikant på vegen. Denne plikten gjelder ikke overfor kjørende fra eller til områder nevnt i første ledd.

	5. På veg med fartsgrense 60 km i timen eller lavere har kjørende vikeplikt for buss når føreren gir tegn om at bussen skal forlate holdeplass. Bussføreren skal unngå fare.

	6. Om nødvendig skal kjørende som møtes, i god tid vike tilstrekkelig til høyre og kjøre sakte eller stanse. Er en del av vegen sperret, har den vikeplikt som har sperringen på sin side.

### Trafikkreglene § 8.Kjørefeltskifte

	1. Kjørende som vil skifte kjørefelt, har vikeplikt for kjørende som befinner seg i det felt det skal kjøres inn i eller som først må krysses.

Tilsvarende gjelder den som vil kjøre ut fra vegkant eller på annen måte endre kjøretøyets plass i sideretning.

Bestemmelsen i første ledd gjelder ikke når antallet vanlige kjørefelt i samme retning reduseres. Farten skal gjensidig tilpasses slik at de kjørende vekselvis kan fortsette uten unødig hinder eller forstyrrelse.

	2. Kjørende i felt for fartsøkning skal tilpasse farten til trafikken i det kjørefelt det skal kjøres inn i. Kjørende i dette feltet skal lette utkjøringen fra feltet for fartsøkning.

Kjørende som vil forlate veg, skal snarest mulig kjøre inn i felt for fartsreduksjon der det finnes.

### Trafikkreglene § 9.Særlige plikter overfor gående

	1. Kjørende skal la gående få tilstrekkelig plass på vegen.

	2. Kjørende som krysser gangveg eller fortau, har vikeplikt for gående. Det samme gjelder kjøring på gågate eller gatetun.

Ved gangfelt hvor trafikken ikke reguleres av politi eller ved trafikklyssignal, har kjørende vikeplikt for gående som befinner seg i gangfeltet eller er på veg ut i det.

	3. Den som vil kjøre forbi til høyre for sporvogn ved holdeplass uten trafikkøy, skal stanse og gi fri veg for passasjerer som stiger av eller vil stige på.

Det samme gjelder for syklende og fører av liten elektrisk motorvogn som vil kjøre forbi til høyre for buss ved holdeplass.

	4. Kjørende skal unngå stans på gangfelt.

Dette nummer gjelder også for fører av sporvogn.

### Trafikkreglene § 10.Fri veg

	1. Trafikant skal gi fri veg for utrykningskjøretøy når føreren varsler med blinkende blått lys. Om nødvendig skal trafikanten stanse.

	2. Trafikant skal gi fri veg og om nødvendig stanse for sporvogn og for jernbanetog.

Før passering av planovergang skal trafikant være oppmerksom på om jernbanetog eller sporvogn nærmer seg. Dette gjelder selv om overgangen er særskilt sikret. Kjørende skal holde så liten fart at stans om nødvendig kan skje i trygg avstand fra overgangen.

	3. Trafikant må ikke hindre eller forstyrre gående i gruppe under tilsyn av leder, prosesjon, begravelsesfølge, militær kjøretøykolonne eller sivilforsvarskolonne.

	4. Nr. 1 og 3 i denne paragraf gjelder også for fører av sporvogn.

### Trafikkreglene § 11.Rygging og vending

	1. Den som rygger eller vender, har vikeplikt for annen trafikant. Er utsikten ikke tilstrekkelig, må det ikke foretas rygging eller vending uten at en annen passer på eller fører ved selvsyn har forvisset seg om at det ikke kan oppstå fare eller skade.

	2. Rygging og vending er forbudt på motorveg og motortrafikkveg eller på inn- eller utkjøringsveg til motorveg og motortrafikkveg.

### Trafikkreglene § 12.Forbikjøring

	1. Forbikjøring skal skje til venstre. Likevel skal følgende gjelde:

	a.	Når forankjørende svinger til venstre eller tydelig forbereder slik sving, skal forbikjøring skje til høyre.

	b.	Forbikjøring av forankjørende eller stillestående sporvogn kan foregå til høyre.

	c.	Er trafikken så tett at kjøretøyene opptar alle kjørefelt i kjøreretningen og kjøres med en fart som er bestemt av kjøretøyet foran, kan kjøretøy i ett felt kjøre forbi til høyre for kjøretøy i annet felt.

	d.	Kjørende i kjørefelt som er forbeholdt bestemte trafikanter, kan kjøre forbi til høyre for kjøretøy i annet felt.

	2. Før forbikjøring skal kjørende forvisse seg om at

	a.	vegen er fri for hinder på tilstrekkelig lang strekning framover,

	b.	den forankjørende ikke har gitt tegn om forbikjøring,

	c.	ingen bakenforkjørende har begynt å kjøre forbi ham,

	d.	det åpenbart lar seg gjøre å komme inn i trafikkstrømmen igjen uten å forstyrre den.

	3. Den som har kjørt forbi til venstre, skal svinge til høyre igjen når forbikjøringen er avsluttet uten å volde fare for eller hindre eller unødig forstyrre den forbikjørte.

	4. Når noen vil kjøre forbi til venstre, skal forankjørende holde så langt til høyre som mulig, og ikke øke farten. Når kjøretøyet beveger seg sakte eller tar stor plass, og vegen er uoversiktlig eller har motgående trafikk, skal føreren om nødvendig vike til høyre og sette ned farten eller stanse.

	5. Forbikjøring er forbudt like foran eller i vegkryss. Dette gjelder ikke

	a.	på kjørebane med to eller flere kjørefelt i kjøreretningen,

	b.	ved forbikjøring til høyre fordi forankjørende svinger til venstre eller tydelig forbereder slik sving,

	c.	når trafikken i krysset reguleres av trafikklyssignal eller politi,

	d.	når trafikken på kryssende veg er pålagt vikeplikt ved offentlig trafikkskilt.

Forbikjøring er forbudt der sikten er hindret ved bakketopp, kurve eller på annen måte. Unntatt er forbikjøring i kjørefelt der motgående trafikk ikke er tillatt.

Bestemmelsene i dette nummer gjelder så langt de passer også ved forbikjøring av sporvogn. De gjelder ikke ved forbikjøring av tohjulskjøretøy som er plassert til høyre i kjørefeltet.

	6. Kjørende som nærmer seg gangfelt, må ikke kjøre forbi kjøretøy eller sporvogn som hindrer noen del av sikten til gangfeltet.

### Trafikkreglene § 13.Særlige bestemmelser om kjørefarten

	1. Kjørende må kunne stanse på den vegstrekning som den kjørende har oversikt over, og foran enhver påregnelig hindring.

	2. Kjørende plikter i særlig grad å holde tilstrekkelig liten fart og om nødvendig stanse straks ved passering av

	a.	barn som oppholder seg på eller ved vegen,

	b.	skolepatrulje,

	c.	person som nytter hvit stokk eller førerhund for blinde,

	d.	annen person som kan antas å lide av lyte eller sykdom som hemmer ham i trafikken,

	e.	sporvogn eller buss som har stanset eller holder på å stanse ved holdeplass.

	3. På gågate eller gatetun må det ikke kjøres fortere enn i gangfart.

	4. På vegstrekninger med særskilt fartsgrense høyere enn 80 km i timen må motorvogn med tillatt totalvekt over 3500 kg eller motorvogn med tilhenger ikke kjøres fortere enn 80 km i timen.

Forbudet i første ledd gjelder likevel ikke for:

	a.	Utrykningskjøretøy

	b.	Motorvogn i gruppe M1 uten tilhenger og med tillatt totalvekt ikke over 7 500 kg. Motorvognen skal være utstyrt med dekk dimensjonert for fartsgrensen på stedet.

	c.	Buss uten tilhenger som kun er registrert i enten klasse III eller bussklasse 3. Slik buss kan likevel ikke kjøre i høyere hastighet enn 100 km i timen. Bussen skal være utelukkende innrettet med sitteplasser, ha setebelter til alle og være utstyrt med dekk dimensjonert for 100 km i timen eller høyere. Regummierte eller banelagte dekk må ikke brukes på forreste aksel. Buss klasse I kan ikke kjøre fortere enn 70 km/t.

	d.	Motorvogn og tilhenger som begge oppfyller kravene i  forskrift om bruk av kjøretøy § 4-4 og  § 4-5. Slik vogntogkombinasjon kan likevel ikke kjøre i høyere hastighet enn 100 km i timen.

	5. (opphevet)

	6. Denne paragraf gjelder så langt den passer også for fører av sporvogn.

### Trafikkreglene § 17.Stans og parkering

	1. Det er forbudt å stanse

	a.	i uoversiktlig kurve, i tunnel, på bakketopp eller på annet uoversiktlig sted,

	b.	i vegkryss eller nærmere enn 5 meter fra vegkrysset. Avstanden regnes fra det punkt hvor fortaukant, kantlinje eller vegkant begynner å runde,

	c.	helt eller delvis på fortau, gangveg eller sykkelveg,

	d.	på gangfelt eller sykkelkryssing eller nærmere enn 5 meter foran slike steder,

	e.	på motorveg og motortrafikkveg eller på inn- eller utkjøringsveg til motorveg og motortrafikkveg,

	f.	nærmere planovergang enn 5 meter,

	g.	i kollektivfelt, i sambruksfelt eller i sykkelfelt, unntatt for buss eller sporvogn på holdeplass.

	h.	på vegutvidelse for holdeplass for buss, drosje eller sporvogn eller nærmere enn 20 meter fra offentlig trafikkskilt for slik holdeplass. Unntatt er av- eller påstigning når den ikke er til hinder for buss, drosje eller sporvogn.

	2. Det er forbudt å parkere

	a.	foran inn- eller utkjørsel,

	b.	på møteplass i vegens hele bredde så langt kjørebanen er utvidet,

	c.	på gågate,

	d.	på gatetun utenom særskilt anviste plasser.

	3. På forkjørsveg med høyere fartsgrense enn 50 km i timen er det forbudt å parkere på kjørebanen.

## 9. Ordrett lovtekst: Vegtrafikkloven (utdrag)

### Vegtrafikkloven § 3.Grunnregler for trafikk.

Enhver skal ferdes hensynsfullt og være aktpågivende og varsom så det ikke kan oppstå fare eller voldes skade og slik at annen trafikk ikke unødig blir hindret eller forstyrret.

Vegfarende skal også vise hensyn mot dem som bor eller oppholder seg ved vegen.

### Vegtrafikkloven § 22.Ruspåvirkning av motorvognfører

Ingen må føre motorvogn når han er påvirket av alkohol eller annet berusende eller bedøvende middel.

Har han større alkoholkonsentrasjon i blodet enn 0,2 promille eller en alkoholmengde i kroppen som kan føre til så stor alkoholkonsentrasjon i blodet, eller større alkoholkonsentrasjon i utåndingsluften enn 0,1 milligram per liter luft, regnes han i alle tilfeller for påvirket av alkohol i henhold til bestemmelsene i loven.

Overstiger konsentrasjon i blodet av annet berusende eller bedøvende middel grenser fastsatt i forskrift gitt med hjemmel i loven, eller en mengde slikt middel i kroppen som kan føre til så stor konsentrasjon av slikt middel i blodet, regnes han i alle tilfeller for påvirket i forhold til bestemmelsene i loven. Dette gjelder likevel ikke hvor overskridelsen skyldes legemiddel inntatt i henhold til gjeldende forskrivning fra lege eller tannlege.

Villfarelse med hensyn til alkoholkonsentrasjonens størrelse fritar ikke for straff. Det samme gjelder villfarelse med hensyn til størrelsen av konsentrasjonen av annet berusende eller bedøvende middel, med mindre slikt middel er inntatt i henhold til gjeldende forskrivning fra lege eller tannlege, jf. tredje ledd.

Fører av motorvogn må ikke nyte alkohol eller ta annet berusende eller bedøvende middel i de første seks timene etter at han er ferdig med kjøringen, når han forstår at det kan bli politietterforskning på grunn av kjøringen eller utviser grov uaktsomhet i så måte. Dette forbudet gjelder likevel ikke etter at blodprøve eller utåndingsprøve er tatt, eller politiet har avgjort at slik prøve ikke skal tas.

Departementet kan gi forskrift om grenser for konsentrasjoner i blodet av annet berusende eller bedøvende middel som nevnt i tredje ledd og § 31 annet ledd.

§ 22 a.Politiets testing av ruspåvirkning

Politiet kan ta alkotest (foreløpig blåseprøve) og foreløpig test av om motorvognfører er påvirket av annet berusende eller bedøvende middel når:

	1.	det er grunn til å tro at han har overtrådt bestemmelsene i § 22 eller § 22 b,

	2.	det er grunn til å tro at han har overtrådt andre bestemmelser som er gitt i eller i medhold av denne lov, og departementet har bestemt at overtredelsen kan ha slik virkning,

	3.	han med eller uten egen skyld er innblandet i trafikkuhell, eller

	4.	han er blitt stanset i trafikkontroll.

Dersom testresultatet eller andre forhold gir grunn til å tro at fører av motorvogn har overtrådt bestemmelsene i § 22 eller § 22 b, kan politiet foreta særskilt undersøkelse av om det forekommer tegn og symptomer på ruspåvirkning og fremstille ham for utåndingsprøve, blodprøve, spyttprøve og klinisk legeundersøkelse for å søke å fastslå påvirkningen. Slik fremstilling skal i alminnelighet finne sted når føreren nekter å medvirke til alkotest eller foreløpig test av om føreren er påvirket av annet berusende eller bedøvende middel.

Utåndingsprøve tas av politiet. Blodprøve og spyttprøve kan tas av lege, sykepleier, helsesekretær eller bioingeniør. Klinisk legeundersøkelse foretas når det er mistanke om påvirkning av andre midler enn alkohol eller andre særlige grunner taler for det.

Departementet gir nærmere bestemmelser om undersøkelsene nevnt i de foregående ledd.

§ 22 b.Pliktmessig avhold

Den som fører motorvogn i stilling eller yrke som medfører befordring av personer eller gods, må i tjenestetiden ikke nyte alkohol eller ta annet berusende eller bedøvende middel.

Tjenestetiden omfatter tidsrommet fra den tid da vedkommende i henhold til sine tjenesteplikter påbegynner utførelsen av slikt arbeid som stillingen krever og inntil arbeidet avsluttes. Forbudet gjelder også i et tidsrom av 8 timer før tjenestetiden begynner.

§ 22 c.Tolletatens testing av ruspåvirkning

Tolletaten kan ta alkotest (foreløpig blåseprøve) og foreløpig test av om motorvognføreren er påvirket av annet berusende eller bedøvende middel når motorvognen er stanset i kontroll etter vareførselsloven § 8-1 første ledd, jf. § 8-2 bokstav b.

Dersom testresultatet gir grunn til å tro at føreren av motorvognen har overtrådt bestemmelsen i § 22, skal politiet straks varsles. Tolletaten kan holde føreren tilbake med makt dersom føreren forsøker å unndra seg testing eller inntil føreren er overlevert politiet. Maktbruken må være nødvendig og stå i forhold til situasjonens alvor, tjenestehandlingens formål og omstendighetene for øvrig.

## 10. Skilt (skiltforskriften, skiltnummer og navn)

- Skilt 202 Vikeplikt
- Skilt 204 Stopp
- Skilt 206 Forkjørsveg
- Skilt 208 Slutt på forkjørsveg
- Skilt 210 Forkjørskryss
- Skilt 362 Fartsgrense
- Skilt 1000 Kjørefeltlinje
- Skilt 1004 Sperrelinje
- Skilt 1012 Kantlinje
- Skilt 1020 Stopplinje
- Skilt 1022 Vikelinje
