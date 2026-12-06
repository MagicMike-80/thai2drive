# Vanskelige teorispørsmål (500) – spesifikasjon for skriving

Status: UTKAST. Ikke godkjent av Michael. Ikke publisert. Alle spørsmål er tekst-only (bilder lages senere av Codex).

## Format (én JSON-fil per pulje, en liste med objekter)
{
 "id": "VQ-<pulje 2 siffer>-<nr 2 siffer>",        // f.eks. VQ-03-17
 "tema": "...",
 "category": "Traffic Signs|Traffic Rules|Right of Way|Safety|Parking|Road Conditions",
 "difficulty": "hard",
 "question": {"no":"","en":"","th":""},
 "options": [ {"id":"A","text":{"no":"","en":"","th":""}}, ... B, C, D ],   // alltid riktig svar som A i kildefilen
 "correctOptionId": "A",
 "explanation": {"no":"","en":"","th":""},          // 2-4 setninger, enkle ord, forklar HVORFOR
 "kilde": "f.eks. Trafikkreglene § 6 nr. 1 / Skiltforskriften § 12 skilt 202 / Vegtrafikkloven § 3",
 "bildebrief": "kort motivbeskrivelse til en senere illustrasjon som IKKE røper svaret"
}

## Krav
- Nivå: vanskelig teoriprøve klasse B. Anvendelse, unntak, tall, rekkefølge, nesten-riktige alternativer. Ikke bare «hva betyr skiltet».
- Norske regler for høyretrafikk, gjeldende regelverk. Ta KUN med regler og tall du er helt sikker på. Er du usikker på paragraf eller tall: velg et annet spørsmål.
- Nøyaktig ETT riktig alternativ. Feilalternativene skal være troverdige, omtrent like lange, og ikke delvis riktige.
- Ikke bruk «alle over», «ingen av disse», «A og B» eller henvisninger til andre alternativer. I kryss-scenarier: bruk «bil 1 / bil 2 / bil 3», aldri bokstavene A-D for kjøretøy.
- Ingen to spørsmål med samme poeng. Variasjon i spørsmålsform.
- Spørsmålet skal kunne forstås uten bilde (scenario beskrives i tekst).
- Norsk: bokmål, klart. EN: naturlig engelsk. TH: naturlig thai. Norske fagord beholdes i parentes i thai-teksten, f.eks. ทางเอก (forkjørsvei), หน้าที่ให้ทาง (vikeplikt). Ikke bland språk ellers i samme felt.
- Bruk Michaels begreper der det passer, men regelverket har forrang. «Kongen og tjeneren» (forkjørsrett/vikeplikt) og HAV-regelen (§ 3) kan nevnes i forklaringen, aldri som eneste begrunnelse.
- Ikke skriv noe om Thai2Drive, Statens vegvesen-tilknytning, elevtall e.l.
