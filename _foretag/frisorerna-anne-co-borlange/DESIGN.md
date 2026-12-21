---
version: 1
namn: Frisörerna Anne & Co, Borlänge
beskrivning: En vintermorgon på Sveagatan. Anne & Co öppnar klockan sju två dagar i veckan och halv åtta tre dagar till, så sidan börjar i mörkblå gryning med ett stort 07:00, en låg sol och deras egen salviagröna färg som åsar vid horisonten.
farger:
  grund: "#161c2e"
  yta: "#1f2740"
  text: "#f4efe6"
  dampad: "#c3c8d4"
  accent: "#a1b09c"
  pa-accent: "#1a2233"
typsnitt:
  rubrik: "DM Serif Display, 400, tracking -0.02em (klockslaget -0.04em)"
  brod: "Work Sans, 17 px (400/600), radlängd ca 65 tecken"
radie: "999 px på knappar och telefon-chip, 0 på allt annat"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: gräddvit grund, salviagrön accent, tunn Cormorant och ett porträttfoto i hero, alltså ungefär deras nuvarande sajt (#778773, Cormorant + Open Sans).
- Vi går ifrån det därför att: det som skiljer Anne & Co i Bokadirekt är tiden. De öppnar 07 på onsdagar och fredagar och 07:30 måndag, tisdag och torsdag, och det är just de tiderna som är fel på deras sajt i dag (08 och 07:30). Sidan tar därför sitt drag från tiden på dygnet: en mörk decembermorgon i Borlänge innan solen kommit upp, för den som vill klippa sig före jobbet.
- Huvuddraget (samma text som `personlig.drag` i data.json): vintermorgonen klockan sju på Sveagatan.
- Närmast i dragloggen: hs-stad-asarum (arbetsdagen som dagsljuslinje, ljusblå). Det draget är en linje över hela dagen på ljus grund; här är det ett enda klockslag och en gryning på mörk grund, och skälet är en verklig avvikelse i deras öppettider.

## Färger
Grunden #161c2e är mörk nattblå som himlen före sju i december, inte petrol och inte grön, och glider i hero över i rosa-grå och varm aprikos #e9b98c nere vid horisonten. Accenten #a1b09c är deras egen ljusa salvia från sajten; den bär knapparna, dagens rad i öppettiderna och linjerna under rubrikerna. Solen och små etiketter ("från sju") i aprikos.

## Typografi
DM Serif Display bär klockslaget 07:00 i jättestorlek (clamp 120–280 px) och alla rubriker; hög kontrast och mjuka serifer som en klassisk salongsskylt. Work Sans 400/600 för bröd, priser och knappar, 16–18 px, aldrig under 13 px. Siffror i tabeller med tabular-nums.

## Layout
1. Hero centrerad, inte vänsterställd: liten etikett "Onsdag och fredag", stort 07:00, H1, en mening om tiderna, EN knapp "Boka en morgontid", betyget som en liten textrad under. Nederst en horisont i SVG: låg sol som stiger en gång vid sidladdning, två lager åsar (salvia och yta-blå).
2. Öppettider direkt efter, med onsdag och fredag märkta "från sju", dagens rad i salvia och källa med datum. Pristillägget efter 18 står i ingressen.
3. Klippning: vuxna och barn i två kolumner, tid och pris per rad.
4. Mer än klipp: peruker, Head Spa, hårförlängning, färg och permanent som text, inga kort.
5. Om oss: 30 års erfarenhet, tre mästarbrev, Lilla Anne & Co på Tunagatan 25.
6. Hitta hit och vanliga frågor.
7. Sidfot.

## Komponenter
Primär knapp: salvia med mörkblå text, helt rund, 56 px hög; hover ljusare, fokus 3 px ljus ring, tryck 1 px ned. Sekundär: 1,5 px ljus kant. Telefonnumret i menyn som rund chip. Prisrad: namn och tid till vänster, pris till höger, tunn linje under.

## Text
Vi-röst, kort, utgår från morgonen.
- "Frisörerna på Sveagatan, öppet före jobbet"
- "Tiden står vid varje klippning, så vet du hur länge du sitter innan jobbet."
- "Tre av oss har mästarbrev."
Vi undviker: "brinner för", "oas", "upplevelse", utropstecken.

## Bilder
Inga bilder. Loggan, galleriet och fotona på nuvarande sajt används inte utan lov. Solen och åsarna är SVG.

## Mobil
Vid 390 och 360 px: Anne & Co till vänster och telefon-chippet till höger i menyn, sedan 07:00 stort och centrerat, H1, raden om tiderna och knappen i full bredd. Horisonten krymper till 120 px. Öppettiderna kommer direkt efter.

## Kända luckor
- Vilka tider gäller onsdag och fredag, 07 (Bokadirekt) eller 08 och 07:30 (sajten)? Sidan följer Bokadirekt.
- Lördag: sajten säger "08:00/09:00-14:00/15:00", Bokadirekt 09–14. Sidan följer Bokadirekt.
- Priser för färg, slingor och förlängning visas inte rad för rad; de finns i bokningen.
- Vill ni visa frisörerna med namn och Lilla Anne & Cos egna tider?
