---
version: 1
namn: Solid El, Saltsjöbaden
beskrivning: Sidan är Solid Els elcentral med locket öppet. Timpriset står på locket och varje tjänst sitter som en märkt säkring i rad, för det är skåpet Rafal byter och märker upp hemma hos kunderna.
farger:
  grund: "#121a2b"
  yta: "#1a2438"
  text: "#e9edf3"
  dampad: "#9aa6b8"
  accent: "#f2b134"
  pa-accent: "#121a2b"
typsnitt:
  rubrik: "Archivo, 800 (600 för etiketter), tracking -0.03em"
  brod: "IBM Plex Sans, 17 px, radlängd ca 65 tecken"
radie: "6 px, en skala för hela sidan (brytarnas vippor 3 px)"
---

## Utgångsläge
- Det självklara valet för en elektriker vore: vit sida, gul blixt, blå knapp och sex ikonkort med tjänsterna.
- Vi går ifrån det därför att: Solid El byter elcentraler med jordfelsbrytare i Saltsjöbaden och Nacka. Skåpet och dess märkta säkringsrad är deras eget arbetsmoment, inte en lånad ram.
- Huvuddraget (samma text som `personlig.drag` i data.json): tjänsterna som märkta säkringar i ett elskåp.

## Färger
Grunden #121a2b är elskåpets mörka insida och ligger nära den mörkblå de redan har på sin sajt. Accenten #f2b134 är indikatorlampans bärnsten och används bara på knappar, timpriset och brytarnas "till"-läge.

## Typografi
Archivo 800 bär rubriker och priser med clamp() (H1 34–68 px), Archivo 600 bär etiketter på brytarna. IBM Plex Sans 400/600 i brödet, 17 px, minst 13 px. Aldrig versaler i brödtext, aldrig mer än två vikter per typsnitt.

## Layout
1. Hero: elskåpets lock med H1, Reco-betyg, stor timprisruta, Ring och Boka videomöte.
2. Tjänster: säkringsraden, en brytare per tjänst med etikett, i två grupper (Hemma och i BRF, Företag och bygge). Sidans enda moment: brytarna slår till en gång vid laddning.
3. Priser: rader med timpris, ROT, servicebil och reglerna för tid och material.
4. Vanliga frågor.
5. Kontakt: Rafal, svar inom ett dygn, öppettider, adress och karta.

## Komponenter
Primärknapp bärnsten med mörk text, sekundär med ljus kant. Hover: ljusare, tryck: 1 px ned, fokus: 3 px bärnstensring. Prislistan som rader med punktlinje, öppettider som tabellrader, kontakt med kartlänk.

## Text
Vi-röst, kort. Exempel: "Vi tar 640 kr i timmen exkl. moms." "Större jobb får en offert." "Ställ en fråga, vi svarar inom ett dygn." Vi undviker "kvalitet i fokus", "vi brinner för", utropstecken och tretal av vana.

## Bilder
Inga bilder. Skåpet, brytarna och etiketterna ritas i CSS och bär sidan.

## Mobil
Vid 390 och 360 px: locket först med telefonnumret klickbart, knappar i full bredd. Säkringsraden blir en vertikal lista med brytaren till vänster och etiketten till höger.

## Kända luckor
- Vilket nummer och vilka tider ska gälla, 073-755 60 92 och vardagar 07–16 eller det som står på Reco?
- Har ni egna bilder från jobb vi får använda?
- Vill ni ha Hanna och ekonomifrågor med på sidan?
- Vilken länk ska "Boka videomöte" gå till?
