---
version: 1
namn: Hårporten, Varberg
beskrivning: Färgprover i hårslingor från mörk kastanj till ljus blond bär sidan, eftersom Hårportens prislista domineras av färg, slingor, blondering och nyansering, och salongen har gjort det på Torggatan sedan 1991.
farger:
  grund: "#2e1813"
  yta: "#3d221b"
  text: "#f6ece2"
  dampad: "#d3bcab"
  accent: "#e8bd6c"
  pa-accent: "#2e1813"
typsnitt:
  rubrik: "Bodoni Moda, 500 (700 för siffror), tracking -0.02em"
  brod: "Mulish, 17 px, radlängd ca 65 tecken"
radie: "2 px på knappar och prover, inget annat rundat"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: ljusrosa eller gräddvit sida, tunn serif, stockfoto på blankt hår och tre kort "Klippning, Färg, Styling".
- Vi går ifrån det därför att: Hårportens egen prislista är nästan bara färgarbeten (1 färg, 2 färger, bottenfärg, folieslingor, helblondering, nyansering). Färgen i håret är deras hantverk, så sidan är byggd av hårfärgsprover.
- Huvuddraget (samma text som `personlig.drag` i data.json): färgprover i hårslingor från kastanj till blond.

## Färger
Grunden #2e1813 är den mörkaste slingan på provkartan, mörk kastanj, så att de ljusa proverna lyser mot den. Accenten #e8bd6c är en honungsblond nyans från samma karta och används bara på bokningsknappar, länkar och en markering per skärm.

## Typografi
Bodoni Moda 500 med hög kontrast för rubriker, som en modetidnings frisyrsida: H1 clamp(44px, 8vw, 96px), H2 clamp(32px, 5vw, 56px). Priser i Bodoni 700. Mulish 400/700 för brödtext 16 till 18 px, aldrig under 13 px. Inga versaler i brödtext.

## Layout
1. Hero: namn, "din frisör i Varberg", 4,9 på Bokadirekt och Boka-knappen till vänster. Till höger (under på mobil) sju hårslingor i CSS från kastanj till blond, som en provkarta. Slingorna fälls ned en gång vid laddning: sidans enda moment.
2. Färg och klipp: prislistan som rader, varje rad med ett litet färgprov i sin nyans.
3. Frans och bryn: kort lista.
4. Innan du bokar: deras egna råd (blondering, långt hår, avbokning).
5. Sedan 1991: Lars och salongen på Torggatan.
6. Vanliga frågor.
7. Hitta hit: tider, adress, karta, ring.

## Komponenter
Primär knapp: honungsblond med kastanjetext, 48 px hög, nästan rak hörn (2 px), hover ljusare, fokus med ljus ring, tryck 1 px ned. Sekundär: genomskinlig med ljus kantlinje. Prisrader: prov, namn, pris i Bodoni. Öppettider som enkel tabell, frågor som details.

## Text
Vi-röst, rak och lugn som på deras sajt.
- "Vill du blondera eller göra en stor förändring? Prata med någon av oss först."
- "Har du väldigt långt eller tjockt hår, ring så bokar vi rätt tid."
- "Vi har klippt och färgat på Torggatan sedan 1991."
Vi undviker: "passion", "skräddarsytt", "upplevelse", utropstecken.

## Bilder
Inga bilder. Slingorna och proverna är CSS-gradienter. Era egna bilder läggs in när ni sagt ja.

## Mobil
Vid 390 px: logotyp och ringknapp överst, rubrik, betyg, Boka i full bredd, sedan slingorna som en låg rad. Prislistans rader staplar namn och pris. Inget går utanför 360 px.

## Kända luckor
- Vill ni visa vilka som jobbar här, med namn?
- Har barbershop, brud/bal och Drybar egna priser ni vill visa?
- Ska ni bara ha Bokadirekt, eller finns det skäl att behålla något annat bokningssystem?
