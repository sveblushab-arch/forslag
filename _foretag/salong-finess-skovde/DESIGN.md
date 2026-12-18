---
version: 1
namn: Salong Finess, Skövde
beskrivning: Hela sidan i salongens egen rosa och beige, där tjänsterna hänger som hårslingor i nyanser, eftersom nyansering ingår i hälften av deras hårtjänster.
farger:
  grund: "#f1b9ad"
  yta: "#efe4cf"
  text: "#3b2a27"
  dampad: "#6b4640"
  accent: "#7d2f3b"
  pa-accent: "#ffffff"
typsnitt:
  rubrik: "Gloock, 400, tracking -0.02em"
  brod: "Outfit, 17 px (400/600), radlängd ca 62 tecken"
radie: "999 px på knappar och slingor, 14 px på ytor"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: vit sida, skrivstilslogga, ett foto av en salongsstol och tre kort "Klippning, Färg, Behandling".
- Vi går ifrån det därför att: Salong Finess säljer nästan allt som "klipp + nyansering" eller "klipp + färg" (4 av 8 hårtjänster på Bokadirekt), och deras egen sajt redan har rosa #FFB6AC och beige #E5D8BE. Färgprovet, slingan som visar en nyans, är deras eget arbetsmoment.
- Huvuddraget (samma text som `personlig.drag` i data.json): tjänsterna som nyanserade hårslingor i deras rosa och beige.

## Färger
Grunden #f1b9ad är deras rosa från sajten, dämpad ett steg så att mörk text bär (7,9:1). Ytan #efe4cf är deras beige. Accenten #7d2f3b är den mörkaste nyansen i slingorna, en djup rosé, och används bara på Boka-knapparna, länkar och en markering per skärm.

## Typografi
Gloock 400 bär rubrikerna med hög kontrast i strecken, som ett salongsnamn i fönstret: H1 clamp(40px, 7.4vw, 86px), H2 clamp(30px, 4.6vw, 52px). Outfit 400/600 för brödtext och priser, 16 till 18 px, aldrig under 13 px. Ingen skrivstil utöver den: deras skrivstilslogga 'Oooh Baby' ersätts av Gloock så att namnet går att läsa i mobilen. Inga versaler.

## Layout
1. Hero: namn och "tidigare Salong Mirelle", H1, betyget 4,9 med källa, Boka och Ring. Till höger (på mobil under) hänger sju slingor från en stång, från ljus beige till djup rosé. Slingorna är sidans enda moment: de svänger in en gång vid laddning.
2. Tjänster: varje hårtjänst är en rad med en liten slinga i sin nyans till vänster och från-priset till höger. Frans och bryn som en kortare lista.
3. Om: Mirelle, frisör sedan 2013 och gesällbrev 2015, tillsammans med Hanna och Tuvali.
4. Vanliga frågor.
5. Hitta hit: tider från Bokadirekt, adress, karta, ring.

## Komponenter
Primär knapp: djup rosé med vit text, helt rundad (som en slinga), 50 px hög, hover mörkare, fokus med 3 px ring i textfärg, tryck skjuts ned 1 px. Sekundär: genomskinlig med 1,5 px kant i textfärg. Prislistan som rader med tunn linje emellan. Öppettider som tabell där dagens rad markeras. Frågor som utfällbara rader.

## Text
Vi-röst, kort, som Mirelle skriver på sin egen sida.
- "Boka direkt på Bokadirekt, eller ring oss."
- "Priserna är från-priser. Exakt pris ser du när du bokar."
- "Vi hette Salong Mirelle innan."
Vi undviker: "skräddarsydda", "vi brinner för", "din skönhetsoas", utropstecken och superlativ.

## Bilder
Inga bilder. Slingorna, stången och prisraderna är SVG och CSS. Era egna bilder läggs in när ni sagt ja.

## Mobil
Vid 390 och 360 px: logga och Boka-knapp i menyn, sedan H1, betyget och Boka/Ring i full bredd. Slingorna kommer efter knapparna, lägre. Prisraderna bryts så att priset står kvar till höger.

## Kända luckor
- Vill ni att "tidigare Salong Mirelle" står kvar, och hur länge?
- Vill Hanna och Tuvali synas med bild och egen text?
- Vilket nummer ska stå: 0761-26 59 04 eller 0733-45 67 09 som också finns som länk på sajten?
- Är tiderna på Bokadirekt de ni vill visa ("Öppettiderna kan variera")?
