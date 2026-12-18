---
version: 1
namn: ICON Hairstudio & Barber, Halmstad
beskrivning: En mörk fotostudio i betonggrått där en ljus fotobakgrund tänds en gång och lyser upp betyget, eftersom ICON beskriver sig som en avskalad, industriell studio och har en egen photoshoot-sida på sajten.
farger:
  grund: "#242423"
  yta: "#2f2f2d"
  text: "#f2efea"
  dampad: "#b9b4ad"
  accent: "#f0a88a"
  pa-accent: "#242423"
typsnitt:
  rubrik: "Unbounded, 700 (500 för mindre rubriker), tracking -0.03em"
  brod: "Instrument Sans, 17 px, radlängd ca 65 tecken"
radie: "0 px på ytor, 999 px bara på knappar"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: svart sida, vit kondenserad versalrubrik, guld eller röd accent, barberarstolpe och tre kort "Klippning, Skägg, Färg".
- Vi går ifrån det därför att: ICON kallar sig hairstudio, beskriver lokalen som "avskalad, modern och industriell" och har en egen photoshoot-sida i menyn. Sidan blir deras studio: betonggrått, en fotobakgrund som svänger från vägg till golv och ett mjukt studioljus.
- Huvuddraget (samma text som `personlig.drag` i data.json): fotostudio där ljuset tänds över betyget.

## Färger
Grunden #242423 är betonggolvet i en industrilokal, varmare än svart. Fotobakgrunden är ljust grå papper. Accenten #f0a88a är en varm hudton, den färg ett studioljus ger huden, och används bara på bokningsknappar, länkar och en markering per skärm. Hemsida24-mallens blå och röda används inte.

## Typografi
Unbounded 700 för rubriker, bred och rak som ICON-loggan: H1 clamp(46px, 10vw, 120px), H2 clamp(30px, 5vw, 54px). Instrument Sans 400/600 för brödtext 16 till 18 px, aldrig under 13 px. Inga versaler i brödtext, versaler bara i loggan.

## Layout
1. Hero: ICON, "frisör och barberare på Storgatan 48", betyget och Boka till vänster. Till höger fotobakgrunden med ljusstativ; ljuset tänds en gång vid laddning och betyget står i ljuset. Det är sidans enda moment.
2. Kort rad: adress, tider, Instagram.
3. Prislistan: hår, bryn, barbering.
4. Studion: deras egen beskrivning av lokalen och Instagram.
5. Bra att veta: avbokning och reklamation.
6. Hitta hit: tider från Bokadirekt, karta, ring.

## Komponenter
Primär knapp: hudton med betongtext, rund (999 px), 48 px hög, hover ljusare, fokus med ljus ring, tryck 1 px ned. Sekundär: genomskinlig med ljus kantlinje. Prisrader med pris i Unbounded. Öppettider som tabell, frågor som details.

## Text
Vi-röst, kort och självsäker som på deras sajt.
- "Frisörer och barberare i samma studio, mitt på Storgatan."
- "Boka på Bokadirekt eller ring oss."
- "Återbud senare än 24 timmar före debiteras med 75 %."
Vi undviker: "trendigaste", "passion", "skräddarsytt", utropstecken.

## Bilder
Inga bilder. Studion, ljuset och stativet är CSS och SVG. Era egna bilder (från era photoshoots) läggs in när ni sagt ja.

## Mobil
Vid 390 px: loggan och numret överst, rubrik, betyg, Boka i full bredd, sedan fotobakgrunden i full bredd. Prisrader staplar namn och pris. Inget går utanför 360 px.

## Kända luckor
- Vilka öppettider gäller, sajtens eller Bokadirektens?
- Vill ni visa stylisterna med namn och bild?
- Är photoshoot en tjänst ni säljer, eller era egna bilder?
- Ska butiken finnas kvar på sajten?
