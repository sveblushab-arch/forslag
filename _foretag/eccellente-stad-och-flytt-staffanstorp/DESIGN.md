---
version: 1
namn: Eccellente Städ och Flytt, Staffanstorp
beskrivning: En mörkgrön sida i deras egen gröna och lime där en förenklad karta över slätten visar Staffanstorp i mitten med Lund och Malmö runt om, eftersom de utgår från Fabriksvägen och kör ut i hela sydvästra Skåne.
farger:
  grund: "#15291a"
  yta: "#1c3422"
  text: "#eef2e6"
  dampad: "#b4c6b3"
  accent: "#b3db02"
  pa-accent: "#15291a"
typsnitt:
  rubrik: "Familjen Grotesk, 700 (500 för små rubriker), tracking -0.03em"
  brod: "Literata, 17 px (400/600), radlängd ca 62 tecken, radavstånd 1.65"
radie: "10 px på knappar och kartan, 0 på rader"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: vit sida, blå eller grön knapp, foto på en städare med handskar och tre ikonkort "Hemstädning, Flyttstädning, Kontor".
- Vi går ifrån det därför att: Eccellente utgår från Fabriksvägen 3D i Staffanstorp och skriver själva att de hjälper kunder i Malmö, Lund och övriga Skåne. Den som söker vill veta "kommer de till mig?", och Staffanstorp ligger mitt emellan. Färgerna är deras egna: grönt #36733F och lime #B3DB02.
- Huvuddraget (samma text som `personlig.drag` i data.json): Staffanstorp mitt på kartan mellan Lund och Malmö.

## Färger
Grunden #15291a är deras gröna #36733F mörkad till åkern en vinterkväll, så att limen syns. Accenten #b3db02 är deras egen lime; den bär Ring-knappen, ortsprickarna och en markering per skärm. Text på lime är grundens gröna (kontrast över 9:1).

## Typografi
Familjen Grotesk 700 bär rubrikerna, rak och svensk, som en skylt på en firmabil: H1 clamp(42px, 7vw, 92px), H2 clamp(30px, 4.4vw, 54px). Literata 400/600 för brödtext, en lugn serif som gör texten personlig och skiljer sidan från alla sans-serif-städsidor. 16 till 18 px, aldrig under 13 px. Inga versaler.

## Layout
1. Hero: plats (Fabriksvägen 3D, Staffanstorp), H1 "Städning och flytt från Staffanstorp", betyget 4,7 på Reco, Ring och Begär offert (tel). Bredvid (under på mobil): kartan med Öresundskusten, Malmö, Lund och Staffanstorp. Prickarna tänds en gång i ordning Staffanstorp, Lund, Malmö. Sidans enda moment.
2. Flyttstädning: från 1 800 kr efter RUT, besiktningsgaranti, fönsterputs ingår.
3. Alla tjänster som rader, utan påhittade priser ("Offert").
4. Det ni kan räkna med: garantier, Trygg-Hansa, RUT på fakturan, samma personal.
5. Kontor och öppettider, vanliga frågor, sidfot.

## Komponenter
Primär knapp: lime med grön text, 10 px radie, 52 px hög, hover ljusare, fokus 3 px ljus ring, tryck 1 px ned. Sekundär: tunn ljus kant. Tjänsterader: namn i Familjen 500, kort text i Literata, "Offert" till höger i dämpad text.

## Text
Vi-röst, rak och praktisk.
- "Vi utgår från Staffanstorp och åker till Malmö, Lund och resten av Skåne."
- "Flyttstädning från 1 800 kr efter RUT, med besiktningsgaranti."
- "Ring så får ni en offert."
Vi undviker: "skinande rent", "vi brinner för", "kvalitet i fokus", utropstecken.

## Bilder
Inga bilder. Kartan är egen SVG, förenklad och märkt som det. Loggan och bilder från sajten används inte utan lov.

## Mobil
Vid 390 och 360 px: logga och telefonnummer i menyn, H1, betyget, Ring i full bredd, sedan kartan. Tjänsteraderna bryts så att "Offert" hamnar under namnet.

## Kända luckor
- Vad kostar hemstädning, fönsterputs och flytt? Sidan säger "Offert" tills ni berättar.
- Hur långt ut i Skåne åker ni?
- Vill ni att offertformuläret följer med till den nya sidan?
- Vilket nummer ska knapparna ringa – 040-28 88 00 överallt?
