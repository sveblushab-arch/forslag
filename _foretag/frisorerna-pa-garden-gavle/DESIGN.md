---
version: 1
namn: Frisörerna på Gården, Gävle
beskrivning: En mörk salviagrön sida där Gavleån rinner i guldlinjer under rubriken, eftersom salongen ligger på Berggrenska gården med utsikt över ån och slottet.
farger:
  grund: "#22302a"
  yta: "#2c3c34"
  text: "#eef0e8"
  dampad: "#b5c2b6"
  accent: "#c9ab6c"
  pa-accent: "#1d2722"
typsnitt:
  rubrik: "Bricolage Grotesque, 800 (500 för små rubriker), tracking -0.035em"
  brod: "Source Sans 3, 17 px (400/600), radlängd ca 65 tecken"
radie: "4 px"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: vit sida, rund porträttbild per frisör i rutnät, salviagrön knapp och skrivstilsrubrik "Välkommen".
- Vi går ifrån det därför att: salongen ligger på anrika Berggrenska Gården mitt i Gävle med utsikt över Gavleån och slottet. Platsen vid vattnet är det ingen annan salong i stan har.
- Huvuddraget (samma text som `personlig.drag` i data.json): Gavleån som rörliga vattenlinjer, salviagrönt och guld.

## Färger
Grunden #22302a är deras egen salviagröna #758B7B mörkad till ån en vinterkväll. Accenten #c9ab6c är deras guld #B39964 ljusad så att den bär på mörkt; den används bara på Boka-knappar, ljusglimtar i vattnet och en markering per skärm. Text på guld är grundens gröna.

## Typografi
Bricolage Grotesque 800 bär rubrikerna, bred och lite egensinnig: H1 clamp(40px, 7.6vw, 92px), H2 clamp(30px, 4.6vw, 54px). Source Sans 3 400/600 för brödtext, 16 till 18 px, aldrig under 13 px. Högst två vikter per typsnitt, inga versaler.

## Layout
1. Hero: H1 "Tio frisörer vid Gavleån", var de finns, betyget med källa, Boka och Ring. Under rubriken rinner ån: lager av SVG-linjer i salvia och guld som glider långsamt i sidled. Det är sidans enda moment.
2. Gesällbrev: stor typografi om att alla tio har gesällbrev och en mästarbrev, utbildning två gånger om året.
3. Tjänster: deras egna tjänstenamn som rader med pris från Bokadirekt; tjänster utan pris står som "Se bokning".
4. Öppettider från Bokadirekt, med tisdag till 20 markerad.
5. Vanliga frågor.
6. Hitta hit: Kyrkogatan 14, karta, ring.

## Komponenter
Primär knapp: guld med grön text, 4 px radie, 50 px hög, hover ljusare, fokus 3 px ljus ring, tryck skjuts ned 1 px. Sekundär: kantlinje i dämpad salvia. Prisrader med tunn linje emellan, tjänstenamnet i Bricolage 500. Öppettider som tabell, dagens rad markerad.

## Text
Vi-röst, saklig och lugn, som en salong med tio frisörer.
- "Vi sitter på Berggrenska gården, mitt i Gävle."
- "Alla tio har gesällbrev."
- "Tisdagar har vi öppet till 20."
Vi undviker: "välkommen till oss", "passion", "din stund av lyx", utropstecken, superlativ.

## Bilder
Inga bilder. Porträtten på er nuvarande sida används inte utan lov. Ån är SVG. Era egna bilder läggs in när ni sagt ja.

## Mobil
Vid 390 och 360 px: logga och Boka i menyn, H1 över två till tre rader, betyget, Boka och Ring i full bredd, sedan vattnet. Prisraderna bryts så att priset står under namnet när det inte får plats.

## Kända luckor
- Vilka tider gäller? Sajten säger mån–fre 07–18 och torsdag till 20, Bokadirekt säger mån–fre 08–18 och tisdag till 20. Sidan visar Bokadirekts tider tills ni sagt vilka som stämmer.
- Vill ni visa alla tio frisörer med namn och bild?
- Ska karriärsidan med ansökningsformuläret följa med?
- Vilka priser gäller för trådnoppning, öronhåltagning och extensions?
