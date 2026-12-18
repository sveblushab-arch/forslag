---
version: 1
namn: Hair Cut Gotland, Visby
beskrivning: Hero i salongens eget svart och gulbeige där en mur av gotländsk kalksten med tinnar reser sig framför rubriken, och resten av sidan står på samma kalksten, eftersom salongen ligger i Visby, staden med ringmuren.
farger:
  grund: "#c3bdad"      # gotländsk kalksten i skugga
  yta: "#d2cdbf"        # stenblock i sol
  text: "#1c1a16"
  dampad: "#4a463c"
  accent: "#141310"     # salongens svart, bär knapparna (text #ded286 eller vit)
  pa-accent: "#ded286"  # deras egen gulbeige, kontrast ca 13:1 mot svart
typsnitt:
  rubrik: "Epilogue, 800 (500 för mellanrubriker), tracking -0.035em"
  brod: "PT Sans (deras eget brödtypsnitt), 17 px 400/700, radlängd ca 65 tecken"
radie: "0 px överallt – sten har raka kanter"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: svart eller rosa sida, skrivstilsrubrik "Välkommen", bildspel med frisyrer och ett rutnät med tjänstekort.
- Vi går ifrån det därför att: salongen ligger i Visby, och det ingen annan salong i landet har är ringmuren och den gotländska kalkstenen. Deras nuvarande sajt är svart med gulbeige (#DED286) och PT Sans, så heron behåller det svarta och det gulbeige, och muren av kalksten tar över under den.
- Huvuddraget (samma text som `personlig.drag` i data.json): ringmurens tinnar i gotländsk kalksten mot deras svarta.

## Färger
Grunden #c3bdad är kalksten i skugga, grå med lite ockra, inte gräddvit. Hero och öppettider ligger på deras eget svarta #141310 med deras gulbeige #ded286 som enda accent där; på stenen bär svarta knappar med gulbeige text Boka. Aldrig lila (deras länkfärg #C594C5 används inte).

## Typografi
Epilogue 800 bär rubrikerna, bred och tung som huggen sten: H1 clamp(44px, 8.4vw, 112px), H2 clamp(32px, 4.8vw, 58px). Mellanrubriker Epilogue 500. PT Sans 400/700 för brödtext och priser, 17 px, aldrig under 13 px. Inga versaler, inga kursiver.

## Layout
1. Hero på svart: "Frisör på Österväg 2 i Visby" och H1 = namnet Hair Cut Gotland, stort. Under reser sig muren: en SVG-silhuett med tinnar och ett torn i kalksten, med fogar mellan blocken, som går rakt över i sidans stengrund. På stenen under muren: betyget 4,7 på Bokadirekt med 10 292 betyg, Boka (svart) och Ring. Muren som reser sig en gång är sidans enda moment. (Första versionen hade rubriken "Klipp, färg och slingor i Visby" med betyg och knappar på svart, men var för lik Salong Skvallertorget i mobilen och gjordes om.)
2. Priser: fyra grupper som rader (namn, tid om den finns, pris), skiftgångar som fogar mellan raderna. Källa: Bokadirekt 18 dec.
3. Öppettider och hitta hit på svart, med tinnar som övre kant (samma form, upp och ned), dagens rad i gulbeige.
4. Vanliga frågor.
5. Sidfot.

## Komponenter
Primär knapp: svart #141310, gulbeige text, 52 px hög, raka hörn; på svart yta inverterad (gulbeige med svart text). Hover: 2 px upp. Fokus: 3 px ring i textfärgen. Tryck: 1 px ned. Sekundär: 2 px kant i textfärgen, transparent. Prisrad: namn PT Sans 18 px, tid dämpad, pris till höger 700, fog 1 px #a59f8e mellan rader.

## Text
Vi-röst, kort och saklig.
- "Vi finns på Österväg 2 i Visby."
- "Priserna är desamma som i bokningen."
- "Boka på Bokadirekt, eller ring oss."
Vi undviker: "välkommen", "passion", "din stund av lyx", utropstecken.

## Bilder
Inga bilder. Logga och bildspel från nuvarande sajt används inte utan lov. Muren är ritad SVG.

## Mobil
Vid 390 och 360 px: namn och numret i menyn, plats, namnet på två rader, muren (120 px), sedan på stenen betyget och Boka och Ring i full bredd, allt inom första skärmen. Prisrader: namn vänster, pris höger, tid under namnet.

## Kända luckor
- Vilka priser gäller, sajtens (t.ex. folieslingor och klippning 1 672 kr) eller bokningens (2 090 kr)? Sidan visar bokningens.
- Vad kostar hårförlängning, och ska den med?
- Vill ni visa vilka som jobbar hos er, med namn?
- Ligger salongen i Östercentrum, och ska det stå "hitta hit" med vägbeskrivning?
