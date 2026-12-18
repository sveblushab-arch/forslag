---
version: 1
namn: Hårteamet, Södertälje
beskrivning: En sida i Hårteamets eget ljusa olivgröna där deras 4 430 betyg på Bokadirekt ritas som ett fält med en turkos prick per betyg, så att mängden syns innan man läser siffran.
farger:
  grund: "#dce4c5"
  yta: "#2c3514"
  text: "#1d2410"
  dampad: "#4a5430"
  accent: "#44521f"
  pa-accent: "#ffffff"
typsnitt:
  rubrik: "Space Grotesk, 700 (500 i mindre rubriker), tracking -0.03em"
  brod: "Libre Franklin, 17 px (400/600), radlängd ca 65 tecken"
radie: "0 px överallt, som knapparna på deras nuvarande sajt"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: rosa eller gräddvit sida, skrivstilsrubrik "Välkommen till oss", porträttbild och tre tjänstekort.
- Vi går ifrån det därför att: Hårteamet har 4 430 betyg på Bokadirekt, fler än någon annan salong vi byggt åt, och snittet är 4,9. En siffra med fyra tecken säger inte hur mycket det är; ett fält med 4 430 prickar gör det. Färgerna är deras egna: ljust oliv #DCE4C5 och turkos #00ACAD från harteamet.nu.
- Huvuddraget (samma text som `personlig.drag` i data.json): 4 430 betyg som ett fält av turkosa prickar.

## Färger
Grunden #dce4c5 är deras egen olivgröna, så sidan känns igen av den som varit på salongen eller sajten. Accenten #44521f är samma oliv mörkad tills vit text klarar 8:1, den bär bara knapparna och dagens rad i öppettiderna. Turkosen #00acad finns bara i prickfältet, aldrig som knapp, så att sidan inte blandas ihop med Skvallertorgets turkosa knappar på mörkt.

## Typografi
Space Grotesk 700 bär rubrikerna, rak och lite teknisk, med tät tracking: H1 clamp(42px, 7.4vw, 96px), H2 clamp(32px, 4.6vw, 56px). Libre Franklin 400/600 för brödtext och priser, 16 till 18 px, aldrig under 13 px. Inga versaler, högst två vikter per familj.

## Layout
1. Hero: plats (Mälaregatan 10, centrala Södertälje), H1, betyget 4,9 med källa, Boka och Ring. På dator står prickfältet till höger, på mobil under knapparna. Fältet är sidans enda moment: det fylls uppifrån och ned en gång när sidan laddas.
2. Priser: urval från Bokadirekt i en mörk oliv yta, raderna med namn, tid och pris. Källa under.
3. Öppettider och hitta hit: tabell med dagens rad markerad, fredag 08–18 som på Bokadirekt, adress och kartlänk.
4. Vanliga frågor.
5. Sidfot.

## Komponenter
Primär knapp: mörk oliv, vit text, rak kant, 54 px hög; hover mörkare, fokus 3 px ring i textfärg, tryck 1 px ned. Sekundär: rak kant med 2 px mörk ram. Prisrad: namn i Libre Franklin 600, tid i dämpad text under, pris till höger. Öppettider som tabell.

## Text
Vi-röst, rak och kort, som en salong med sju anställda i centrum.
- "Vi finns på Mälaregatan 10, mitt i Södertälje."
- "Fredagar öppnar vi redan klockan åtta."
- "Boka på Bokadirekt, eller ring oss."
Vi undviker: "välkommen", "passion", "det lilla extra" som rubrik, utropstecken.

## Bilder
Inga bilder. Loggan, Instagram-bilderna och fotona på nuvarande sajt används inte utan lov. Prickfältet är SVG.

## Mobil
Vid 390 och 360 px: logga och telefonnummer i menyn, plats, H1 på tre till fyra rader, betyget, Boka och Ring i full bredd, sedan prickfältet. Prisraderna har namn och pris på samma rad, tiden under namnet.

## Kända luckor
- Stänger ni 17 eller 18 på fredagar? Sidan följer Bokadirekt (18) tills ni sagt till.
- Vilka priser gäller för vanlig klippning utan färg? Vi visar bara det som står på Bokadirekt.
- Vill ni visa vilka som jobbar i salongen, med namn?
- Ska fransförlängning och hårförlängning få en egen del?
