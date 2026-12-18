---
version: 1
namn: Marielles Hudvård, Sundsvall
beskrivning: Hela sidan ligger i Marielles eget guld, och hudens tillstånd som de själva listar på sin sajt (aknehud, rosacea, torr hud) står som ett stort kursivt register i deras Cormorant Garamond, eftersom de börjar varje besök med en helhetsbedömning av huden.
farger:
  grund: "#e0c17f"
  yta: "#2a1720"
  text: "#2b1d20"
  dampad: "#5a4038"
  accent: "#9e0049"
  pa-accent: "#ffffff"
typsnitt:
  rubrik: "Cormorant Garamond, 500 och 500 kursiv, tracking -0.02em"
  brod: "Figtree, 17 px, radlängd ca 65 tecken"
radie: "2 px på knappar, 0 på ytor"
---

## Utgångsläge
- Det självklara valet för en hudvårdssalong vore: vit eller gräddvit sida, rosa/beige pastell, en ansiktsbild med slät hud, tre ikon-kort "Ansikte, Kropp, Spa" och en serif-rubrik om "din bästa hud".
- Vi går ifrån det därför att: Marielles egen sajt listar inte tjänster utan hudens tillstånd (aknehud, akneärr, känslig hud, rosacea, torr hud, hyperpigmenterad hud, hudföryngrande) och säger att de börjar med en helhetsbedömning. Sidan börjar därför i huden, inte i behandlingen. Grunden är deras eget guld #E0C17F (Design DNA, mätt 18 dec), som en hel färgyta i stället för en tunn detalj, och det ockra tonar samtidigt in i stenstadens puts runt Kyrkogatan.
- Huvuddraget (samma text som `personlig.drag` i data.json): hudens tillstånd som kursivt register på deras guld.

## Färger
Grunden #e0c17f är Marielles eget guld från loggan och sajten, nu som hel yta; det är en färgad grund, inte gräddvit. Accenten #9e0049 är deras rosa #E8006C mörkad så att vit knapptext och länkar på guldet klarar 4,5:1; den bär bara Boka, Ring och länkar. Prislistan ligger på en mörk plommonyta #2a1720 (deras grå text #4D4848 dragen mot rosa) med guldrubriker, så att priserna blir sidans lugna kvällsrum.

## Typografi
Cormorant Garamond är deras eget rubriktypsnitt. H1 clamp(40px, 7.4vw, 92px) i 500, registret clamp(34px, 5.6vw, 72px) i 500 kursiv, H2 clamp(32px, 4.6vw, 56px). Figtree 400/600 för brödtext 16 till 18 px, priser i Figtree 600 med tabellsiffror. Aldrig versaler i etiketter, aldrig mer än två vikter per typsnitt.

## Layout
1. Hero: meny (namn, tre länkar, numret), till vänster H1 "Hudvård på Kyrkogatan i Sundsvall sedan 1998", betyget med källa, Boka och Ring. Till höger registret: sju hudtillstånd i stor kursiv, ett per rad med tunn linje under. Registret kommer in rad för rad en gång vid laddning; det är sidans enda moment.
2. Kort rad: adress, bokade behandlingar mån–fre 09–18, drop-in i butiken 12–13.
3. Behandlingar och priser på plommon: ansikte, massage (friskvård), fransar och bryn, konsultation.
4. Sedan 1998: deras egen beskrivning, produkterna de arbetar med, podden.
5. Bra att veta: avbokning, bokning, drop-in.
6. Hitta hit: adressen stor, tider, numret stort, Boka.

## Komponenter
Primär knapp: #9e0049 med vit text, 48 px hög, radie 2 px, hover mörkare, fokus med 2 px ring i texten, tryck 1 px ned. Sekundär: genomskinlig med mörk kantlinje. Registerrader är länkar till prislistan, understrykning ritas vid hover. Prisrader: namn och tid till vänster, pris till höger. Frågor som details.

## Text
Vi-röst, saklig och varm som på deras sajt, utan superlativ.
- "Vi börjar med din hud: en helhetsbedömning innan vi föreslår behandling."
- "Bokade behandlingar mån–fre 09–18. Vi öppnar på din bokade tid."
- "Sent avbokad tid debiteras med 50 %."
Vi undviker: "lyx", "världsklass", "den bästa versionen av dig själv", utropstecken, kundcitat.

## Bilder
Inga bilder. Guldytan, typografin och registret bär sidan. Era egna bilder och er logga läggs in när ni sagt ja.

## Mobil
Vid 390 px: namnet och numret överst, H1, betyget, Boka och Ring i full bredd, sedan registret i full bredd. Prisrader staplar namn och pris. Inget går utanför 360 px.

## Kända luckor
- Vill ni att presentkort och webbutiken får en egen plats på sidan?
- Ska Specialistläkarhuset (botox och fillers) synas här eller på egen sida?
- Vilka av era 226 behandlingar vill ni lyfta först?
- Får vi använda era egna bilder och er logga?
