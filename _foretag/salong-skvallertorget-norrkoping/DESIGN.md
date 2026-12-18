---
version: 1
namn: Salong Skvallertorget, Norrköping
beskrivning: En kolgrå sida i salongens egna svart och turkos där varje behandling visas som en turkos stapel efter hur länge man sitter i stolen, från tio minuter för håltagning till tre och en halv timme för keratin.
farger:
  grund: "#1e2022"
  yta: "#282b2e"
  text: "#eceeec"
  dampad: "#a9b2b2"
  accent: "#79e3df"
  pa-accent: "#10302e"
typsnitt:
  rubrik: "Instrument Serif, 400 (normal och kursiv), tracking -0.02em"
  brod: "Hanken Grotesk, 17 px (400/600), radlängd ca 65 tecken"
radie: "999 px på knappar, 0 på allt annat"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: rosa eller gräddvit sida, skrivstilsrubrik "Välkommen till oss", ett rutnät med tjänstekort och en porträttbild.
- Vi går ifrån det därför att: Salong Skvallertorget gör allt från en kvarts skäggtrimning till keratin på 210 minuter, och Bokadirekt anger tiden för varje behandling. Det är det kunden faktiskt undrar ("hur länge tar det?"), och ingen annan salong visar det. Färgerna är deras egna: sajten är svart/grå med turkosa länkar.
- Huvuddraget (samma text som `personlig.drag` i data.json): behandlingstiden som turkosa staplar i minuter.

## Färger
Grunden #1e2022 är deras egen #242424 lite kallare, så att turkosen lyser som på deras nuvarande sida. Accenten #79e3df är deras egen turkos; den bär Boka-knappen, staplarna och en markering per skärm. Text på turkos är mörk petrol #10302e.

## Typografi
Instrument Serif bär rubrikerna, smal och lite högtidlig, som en skylt på Kungsgatan: H1 clamp(46px, 8vw, 104px), H2 clamp(34px, 5vw, 60px), kursiv bara för salongens namn i loggan. Hanken Grotesk 400/600 för brödtext och priser, 16 till 18 px, aldrig under 13 px. Inga versaler.

## Layout
1. Hero: plats (Kungsgatan 39, centrala Norrköping), H1 "Klipp, färg och fransar på Kungsgatan", betyget 4,7 på Bokadirekt, Boka och Ring. Under: minutlinjalen, en tunn skala 0 till 210 min där fyra behandlingar ritas ut som staplar som växer in en gång. Sidans enda moment.
2. Priser: alla behandlingar som rader med namn, pris och en stapel för tiden. Grupperade som på Bokadirekt. Källa under.
3. Öppettider och hitta hit.
4. Vanliga frågor.
5. Sidfot.

## Komponenter
Primär knapp: turkos pill, mörk text, 52 px hög, hover ljusare, fokus 3 px ljus ring, tryck 1 px ned. Sekundär: pill med tunn ljus kant. Prisrad: namn i Instrument Serif 24 px, pris till höger i Hanken 600, under en 4 px stapel i turkos med minuter i dämpad text. Öppettider som tabell med dagens rad i turkos.

## Text
Vi-röst, kort och vardaglig.
- "Vi sitter på Kungsgatan 39, mitt i stan."
- "Klipp tar 30 till 45 minuter. Slingor räknar vi tre timmar."
- "Boka på Bokadirekt, eller ring."
Vi undviker: "välkommen", "din stund av lyx", "passion", utropstecken.

## Bilder
Inga bilder. Logga och bilder från nuvarande sajt används inte utan lov. Staplarna är CSS.

## Mobil
Vid 390 och 360 px: logga och Ring i menyn, H1 på tre rader, betyget, Boka och Ring i full bredd, sedan linjalen. Prisraderna har namn och pris på en rad när det får plats, annars priset under.

## Kända luckor
- Gäller Bokadirekts priser (Dam 440 kr) eller prislistan på sajten (420 kr)? Sidan visar Bokadirekts tills ni sagt till.
- Lördagar: alltid 10–14, eller "enligt överenskommelse" som på sajten?
- Vad kostar vaxning och nagelvård?
- Vad ska stå under "Salongen" – vilka är ni?
