---
version: 1
namn: H&S Städ, Asarum
beskrivning: En ljus arbetsdag i deras egen himmelsblå, där en dagslinje från 08 till 16 bär sidan, eftersom Helen och Sandra bara städar dagtid, helgfria vardagar 8–16.
farger:
  grund: "#a8d5e4"
  yta: "#cfe8f0"
  text: "#0e192a"
  dampad: "#2b475a"
  accent: "#0e192a"
  pa-accent: "#ffffff"
typsnitt:
  rubrik: "Red Hat Display, 800 (500 för mellanrubriker), tracking -0.03em"
  brod: "Atkinson Hyperlegible, 17 px, radlängd ca 62 tecken"
radie: "14 px"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: vit sida, blå knapp, tre ikonkort med "Hemstädning, Kontor, Flytt" och en glad stockbild på en mopp.
- Vi går ifrån det därför att: Helen och Sandra skriver själva att de arbetar helgfria vardagar mellan 8.00 och 16.00. Deras arbetsdag är det enda tydliga faktum om hur de jobbar, så sidan byggs runt den dagen i stället för runt ikoner.
- Huvuddraget (samma text som `personlig.drag` i data.json): arbetsdagen 08 till 16 som en dagsljuslinje.

## Färger
Grunden #a8d5e4 är deras egen himmelsblå (#9ed3e4 på dagens sajt, Design DNA 18 dec), alltså dagsljuset mellan 8 och 16 i Asarum, och den gör sidan till en färgad grund i stället för gräddvit. Accenten #0e192a är deras eget marinblå och bär bara knappar, länkar och dagslinjens markör; kontaktdelen längst ned är samma marinblå, som när arbetsdagen tar slut.

## Typografi
Red Hat Display 800 bär rubrikerna, rak och vänlig utan att bli lekfull: H1 clamp(38px, 8vw, 96px), H2 clamp(28px, 4.6vw, 52px). Namnen Helen och Sandra sätts stort i samma typsnitt. Atkinson Hyperlegible 400/700 för brödtext, 16–18 px, aldrig under 14 px; den är byggd för läsbarhet, vilket passar en sida som mest läses i telefonen. Inga versaler, inga etiketter ovanför rubriker, högst två vikter per typsnitt.

## Layout
1. Hero: vad (hemstäd och kontorsstäd), var (Asarum, Karlshamns kommun), betyget 4,8 på Reco med 24 omdömen, Ring-knappen. Under: dagslinjen 08–16 i full bredd med timmarkeringar. Linjen fylls en gång vid laddning, det är sidans enda moment.
2. Tjänster: två rader, Hemstädning och Kontor och mindre företag, med pris "Fråga oss".
3. Vi som städar: Helen och Sandra stort, två meningar i deras röst.
4. Vanliga frågor: deras fyra egna frågor (område, hemstäd, företag, arbetstider).
5. Kontakt i marinblått: numret, tider, adress, kartlänk.

## Komponenter
Primär knapp: marinblå med vit text, 52 px hög, radie 14 px, hover ljusare marinblå, fokus med 3 px vit+marinblå ring, tryck skjuts ned 1 px. Sekundär: genomskinlig med 2 px marinblå kant. I marinblå kontaktdel byts den primära till vit med marinblå text. Tjänster som rader med tunn linje mellan, inga kort. Öppettider som tabell. Frågor som utfällbara rader.

## Text
Vi-röst, kort, deras egna ord där det går.
- "Helen och Sandra heter vi som driver H&S Städ."
- "Vi städar vardagar mellan 8 och 16."
- "Ring så pratar vi om vad ni behöver."
Vi undviker: "skräddarsydda städlösningar", "vår passion", "högkvalitativ", "Vi finns här för dig!", utropstecken och tretal av vana.

## Bilder
Inga bilder. Dagslinjen, färgen och typografin bär sidan. Inga bilder från deras sajt, inga stockfoton. Era egna bilder läggs in när ni sagt ja.

## Mobil
Vid 390 och 360 px: menyn visar H&S Städ och en Ring-knapp högst upp. Rubrik, ort, betyg och Ring-knappen i full bredd ryms på första skärmen, dagslinjen direkt under. Tjänsteraderna staplas, priset under namnet. Inget sticker ut i sidled.

## Kända luckor
- Vilket nummer ska gälla, 070-382 27 90 eller 076-039 59 74, eller båda?
- Har ni fasta priser eller timpris som kan stå på sidan, och drar ni RUT direkt på fakturan?
- Vilka orter utöver Asarum och Karlshamn vill ni nämna?
- Vill ni ha med bilder från era egna jobb?
