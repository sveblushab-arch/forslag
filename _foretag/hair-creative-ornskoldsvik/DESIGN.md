---
version: 1
namn: Hair Creative, Örnsköldsvik
beskrivning: Hela sidan står på salongens egen mörka teal, och under rubriken ligger tre strandvallar av rundad klappersten som stiger ett steg var, eftersom bolaget heter Hair Creative High Coast och salongen ligger i Örnsköldsvik vid Höga kusten.
farger:
  grund: "#0d3b37"      # deras egen mörkgröna teal (#0C554E på sajten) en kväll, djupare
  yta: "#124843"        # samma teal ett steg ljusare, för priserna
  text: "#edf4f1"
  dampad: "#a3c6bf"
  accent: "#55bdbc"     # deras egen turkos från sajten, bär knapparna
  pa-accent: "#08211f"  # mörk teal på turkos, kontrast ca 8:1
typsnitt:
  rubrik: "Fraunces, 600 (400 för mellanrubriker), tracking -0.03em"
  brod: "Public Sans, 17 px 400/600, radlängd ca 62 tecken"
radie: "999 px på knappar (som deras egna runda knappar), 0 px på allt annat"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: vit sida med turkos knapp, ett bildspel med frisyrer, "Välkommen till oss" och tre kort Klippning, Färg, Skägg.
- Vi går ifrån det därför att: bolaget heter Hair Creative High Coast AB och salongen ligger på Torggatan i Örnsköldsvik, mitt i Höga kusten. Det som bara finns där är landhöjningen och klapperstensfälten, strandvallar av rundade stenar i trappsteg. Deras egen identitet (turkos #55BDBC och mörk teal #0C554E, runda knappar) behålls som färger.
- Huvuddraget (samma text som `personlig.drag` i data.json): klappersten i strandvallar från Höga kusten under namnet.

## Färger
Grunden #0d3b37 är deras egen teal (#0C554E) gjord djupare, så att sidan känns som deras och inte som en ny byrås. Accenten #55bdbc är turkosen från deras sajt och används bara på Boka-knappen, dagens rad i öppettiderna och betyget. Stenarna är rödgranit och grå klapper (#a38c84, #8a766f, #c2b3aa, #6e5f5a), aldrig accentfärg.

## Typografi
Fraunces 600 bär namnet och rubrikerna, en mjuk serif med lite kant, som passar "Kreativitet" i deras ledord men inte blir sirlig: H1 clamp(54px, 12vw, 150px), H2 clamp(32px, 5vw, 60px). Mellanrubriker Fraunces 400. Public Sans 400/600 för brödtext och priser, 17 px, aldrig under 13 px. Inga versaler, ingen kursiv, ingen färgad enskild rubrikdel.

## Layout
1. Hero på teal: "Frisör på Torggatan i Örnsköldsvik", H1 Hair Creative, betyget 4,8 på Bokadirekt (4 756 betyg), Boka tid och Ring. Under det tre strandvallar av klappersten som stiger åt höger, var och en på en egen avsats. Vallarna som lyfts upp en gång (landhöjningen) är sidans enda moment.
2. Priser: fyra grupper som rader (namn, tid, pris) på ytan #124843. Elevbehandlingarna får en egen rad överst i gruppen med en mening om att salongen tar emot frisörelever.
3. Om salongen: "En hårsalong för alla", deras tre ledord som de skriver dem, Sveriges Frisörföretagare och frisörlicens.
4. Öppettider och hitta hit: Torggatan 3H, kvällsöppet tisdag och onsdag till 20, dagens rad i turkos.
5. Tre vanliga frågor.
6. Sidfot.

## Komponenter
Primär knapp: turkos #55bdbc, text #08211f, 52 px hög, helt rundad som på deras sajt. Hover: 2 px upp. Fokus: 3 px ring i textfärgen. Tryck: 1 px ned. Sekundär: 2 px kant i rgba(text,.5), transparent, samma form. Prisrad: namn Public Sans 17 px, tid dämpad under, pris 600 till höger, 1 px linje rgba(text,.14).

## Text
Vi-röst, kort och saklig.
- "Vi finns på Torggatan 3H i Örnsköldsvik."
- "Tisdag och onsdag har vi öppet till 20."
- "Hos våra elever kostar en klippning 355 kr."
Vi undviker: "välkommen", "passion", "unik upplevelse", utropstecken.

## Bilder
Inga bilder. Logga och bilder från nuvarande sajt används inte utan lov. Stenarna är ritad SVG.

## Mobil
Vid 390 och 360 px: namn och numret i menyn, plats, namnet på två rader, betyget, Boka och Ring i full bredd inom första skärmen, sedan stenvallarna (150 px), den översta vallen börjar halvvägs in så att trappstegen syns. Prisrader: namn vänster, pris höger, tid under namnet. Inga kolumner.

## Kända luckor
- Är adressen Torggatan 3 (sajten) eller 3H (Bokadirekt)? Sidan visar 3H.
- Vilka av de 39 behandlingarna vill ni visa, och ska permanent och hårförlängning med pris?
- Vill ni visa vilka som jobbar hos er, med namn?
- Hur hittar man in till Torggatan 3H, finns en ingång från gården?
