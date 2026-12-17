---
version: 1
namn: Alles Fönsterputs, Varberg
beskrivning: En vinterkväll över Kattegatt i djupblått där en enda ren ruta i solnedgångsorange bär numret och fastpriset, eftersom firman putsar längs Hallandskusten.
farger:
  grund: "#14213d"
  yta: "#1c2c4f"
  text: "#eef2f8"
  dampad: "#a9b6cc"
  accent: "#f08a4b"
  pa-accent: "#14213d"
typsnitt:
  rubrik: "Syne, 800 (600 för mindre rubriker), tracking -0.03em"
  brod: "Nunito Sans, 17 px, radlängd ca 65 tecken"
radie: "6 px"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: ljusblå himmel, vit sida, skrapa-ikon och tre ikonkort.
- Vi går ifrån det därför att: Alles Fönsterputs utgår från Varberg och putsar längs Hallandskusten, där vinterkvällen över Kattegatt är mörkblå med en orange rand i väster.
- Huvuddraget (samma text som `personlig.drag` i data.json): västkustkväll med en ren ruta.

## Färger
Grunden #14213d är kvällshavet utanför Varberg, ytorna är ett snäpp ljusare blå som vattnet närmast land. Accenten #f08a4b är solnedgången och används bara på ringknappar, rutans ram och en markering per skärm; texten på accenten är grundens blå.

## Typografi
Syne 800 bär rubrikerna, bred och rak som en horisont: H1 clamp(38px, 7vw, 84px), H2 clamp(28px, 4.4vw, 48px). Nunito Sans 400/700 för brödtext, 16 till 18 px, aldrig under 13 px. Inga versaler i brödtext, högst två vikter per typsnitt.

## Layout
1. Hero: rubrik, betyg och havshorisont (SVG-linje) till vänster, den rena rutan med numret och fastpriset till höger. Rutan är sidans enda moment: den putsas fram en gång vid laddning.
2. Det vi putsar: tjänsterna som rader längs en kustlinje.
3. Hög höjd: 18 m utan stege som stor typografi.
4. Så går det till: fyra steg.
5. Valmir och Altin.
6. Område: Halland och Västra Götaland.
7. Vanliga frågor.
8. Kontakt: tider, adress, karta, ring.

## Komponenter
Primär knapp: orange med blå text, 48 px hög, hover ljusare, fokus med ljus ring, tryck skjuts ned 1 px. Sekundär: genomskinlig med ljus kantlinje. Tjänster som rader med en punkt på en lodrät kustlinje och "Fast pris" till höger. Öppettider som enkel tabell. Frågor som utfällbara rader.

## Text
Vi-röst, kort och rak.
- "Ni får ett fast pris innan vi kommer."
- "Vi tar höga fönster med renvatten och lång stång, utan stege."
- "Inga abonnemang. Ring när det behövs."
Vi undviker: "skräddarsydda lösningar", "kvalitet i varje detalj", "vi brinner för", superlativ och utropstecken.

## Bilder
Inga bilder. Kvällshimlen, horisonten och rutan är CSS och SVG. Era egna bilder läggs in när ni sagt ja.

## Mobil
Vid 390 och 360 px kommer rubriken först, sedan rutan i full bredd med ringknappen i full bredd. Menyn visar logotyp och en liten ringknapp högst upp. Raderna staplas, inget sticker ut i sidled.

## Kända luckor
- Vill ni ha med bilder från era egna jobb?
- Ska formuläret vara kvar, eller räcker det med telefon?
- Hur vill ni beskriva er två själva, utöver att ni grundade firman?
