---
version: 1
namn: Ivans salong, Köping
beskrivning: Ivans salong har ingen egen sida. Sidan ger dem en egen adress bokstavligt, med deras gatuskylt Östra Långgatan 5 i emaljblått och vitt och husnumret i varmgult. Hår, färg, fransar och bryn, och laser står sedan var för sig.
farger:
  grund: "#1f4fb5"
  yta: "#f5f1e6"
  text: "#ffffff"
  dampad: "#dbe4f7"
  accent: "#ffcf4a"
  pa-accent: "#14213d"
typsnitt:
  rubrik: "Unbounded, 700, tracking -0.035em"
  brod: "Figtree, 17 px (400/600), radlängd ca 65 tecken"
radie: "14 px på knappar, 12 px på telefon-chip, 16 px på skylten, 0 på allt annat"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: rosa eller beige grund, tunn serif, en bild på en kvinna med fransar och tre kort med "Hår, Fransar, Bryn".
- Vi går ifrån det därför att: det som saknas för Ivans salong är en egen plats på nätet. I dag står allt de gör i en enda lång lista på Bokadirekt, som avslutas med "Det är bara att komma till Östra långgatan 5 i det vackra köping". Adressen är det de själva lyfter, så sidan börjar med deras gatuskylt.
- Huvuddraget (samma text som `personlig.drag` i data.json): gatuskylten Östra Långgatan 5 i emaljblått.
- Det är ingen lånad ram från en annan värld: skylten är deras egen gata, och den är bara heron. Resten av sidan är vanlig typografi.

## Färger
Grunden #1f4fb5 är koboltblå som en emaljerad gatuskylt, mättad och ljusare än de mörka salongerna i loggen. Skylten själv är djupare #12306f med vit kant. Accenten #ffcf4a, varmgult, bär husnumret 5, knapparna och dagens rad i öppettiderna. Prislistan och Hitta hit ligger på ljus pappersvit #f5f1e6 med mörkblå text, så sidan växlar mellan gata och papper.

## Typografi
Unbounded 700 för skylten och rubrikerna: bred och rund som skyltbokstäver. Figtree 400/600 för bröd, priser och knappar, 16–18 px, aldrig under 13 px.

## Layout
1. Hero: skylten först på mobil (till höger på dator), sedan H1, en mening om behandlingarna och tiderna, EN gul knapp "Boka tid" och betyget som liten rad bredvid. Skylten svänger in en gång vid laddning, som en skylt som just hängts upp.
2. Priser "Allt vi gör, del för del" på ljus yta: fyra delar (Klippning, Färg och mer, Fransar och bryn, Laser), var och en med rubrik till vänster och prisrader till höger, avdelade med en tjock mörkblå linje.
3. Öppettider med källa, och personalen med förnamn från Bokadirekt.
4. Hitta hit på ljus yta.
5. Sidfot i skyltens djupblå.

## Komponenter
Primär knapp: gul med mörkblå text, 14 px radie, 56 px hög; hover ljusare gul, fokus 3 px gul ring, tryck 1 px ned. Sekundär: 2 px kant. Telefonnumret i menyn som vit chip med mörk text. Prisrad: namn till vänster, pris till höger, tunn linje.

## Text
Vi-röst, rak och kort.
- "Hår, fransar och bryn mitt i Köping"
- "Fyra sorters behandlingar under samma tak."
- "Hos oss jobbar Ivan, Sanar och Gera, och Felicia som går som elev."
Vi undviker: "skönhetsupplevelse", "passion", utropstecken.

## Bilder
Inga bilder. Skylten är SVG. Inga bilder från Bokadirekt eller Instagram.

## Mobil
Vid 390 och 360 px: Ivans salong och telefon-chippet i menyn, sedan skylten i full bredd, H1, raden om behandlingar och tider, Boka tid i full bredd och betyget centrerat under. Prisdelarna staplas med rubriken ovanför raderna.

## Kända luckor
- Tid per behandling visas inte, priserna är intervall från Bokadirekt.
- Har ni en logga eller en riktig skylt vid dörren ni vill ha med?
- Vill ni visa personalen med foto och vad var och en gör?
