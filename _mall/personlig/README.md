# Signatur Personlig 3.0 (Elliots order 17 dec 2026)

Från 17 dec får **varje nytt förslag** en egen, personlig sida. Mallsidan (`_mall/template.html`, bento) används inte längre för nya leads. Redan skickade förslag ändras inte.

Referenser i den här mappen (påhittade företag, bara exempel på nivån):
- `linnea.html` – Bageriet Linnea, Gävle. Fraunces + Inter, gräddvit och skogsgrön, varm foto-hero, produkter som kort, berättelse med signatur.
- `nordkant.html` – Nordkant Barber, Sandviken. Space Grotesk + Inter, grafit och mässing, helbild-hero, prislista som rader.
- `nordkant_fore.html` – samma barberare som en typisk gammal sida. Så ser det ut som vi ersätter.

De två ska inte gå att förväxla. Det är hela poängen.

## Designsmak (från 18 dec, skillen hemsidebyra-designsmak)
Ladda skillen `hemsidebyra-designsmak` innan du väljer uttryck (prefix anthropic-skills: kan behövas). Finns den inte: följ punkterna här.
- **Skriv först det självklara valet** för branschen i en rad och gå ifrån det med ett faktum om just dem (plats, material, arbetsmoment, tid på dygnet). Inte en lånad ram från en annan värld (anslag, blåritning, anteckningsblock) – det draget är redan förbrukat, se `drag.md`.
- **Skriv `_foretag/<slug>/DESIGN.md`** från `DESIGN-mall.md` innan sida.html. Kort, men alla rubriker ifyllda.
- **`personlig.drag`** i data.json = huvuddraget i några ord. bygg.py stoppar om det saknas, om det är samma som ett av de 6 senaste dragen, och om grunden är ljus/gräddvit när minst 4 av de 6 senaste också är det.
- **Lägg till en rad överst i `drag.md`** när sidan är GODKÄND.

## Arbetsgång per lead
1. **Läs av företaget** (bara verifierade uppgifter): vad de gör, vem som driver det, ort, ton, särdrag, tjänster och priser, öppettider, betyg med källa. Lyft: mät deras färger med Design DNA (`stil_fran_sajt.py`) och använd dem som utgångspunkt.
2. **Skriv konceptet i en mening** innan du kodar, t.ex. "skandinavisk barberare med verktygsbänk, grafit och mässing". Det går i `data.json` → `personlig.koncept`.
3. **Välj uttryck** som passar just dem: eget rubriktypsnitt (Google Fonts eller egna woff2 i `<slug>/f/`), brödtypsnitt, bakgrund, accent och hero-uppbyggnad. bygg.py stoppar om samma rubriktypsnitt + accent eller samma hero redan används i samma bransch, och om rubriktypsnittet finns bland de 6 senaste personliga sidorna.
4. **Skriv `_foretag/<slug>/sida.html`**: en fil med egen CSS, mobil först. Texten i företagets röst (vi/jag), kort och konkret. Inga påhittade citat, omdömen, personal, siffror eller priser. Okänt pris = "Fråga oss" eller "Se bokning".
5. **data.json**: `"personlig": {"koncept", "drag", "rubrikfont", "brodfont", "acc", "bg", "hero", "knapp" (valfri), "jamfordMed": "<slug>"}`. Övriga fält som vanligt (text, pitch, mejl, svagheter osv.).
6. `python3 _verktyg/bygg.py <slug>` lägger på säljkitet (`_mall/saljkit.html`: förhandsvisningsbanner, "Se förslaget", säljpanel med räknare, ja-vägar sms/ring/mejl), noindex, JSON-LD och besöksräknaren (forslag_visning, panel_oppnad, ja_klick). Skriv aldrig egen säljpanel.
7. `python3 _verktyg/kontroll.py <slug>` ska säga GODKÄND på 1366/390/360. Titta själv på dator.png och mobil.png, och lägg dem bredvid förra personliga sidan i samma bransch (`jamfordMed`). Förväxlingsbara = gör om.

## Krav på sida.html
- `<head>` och `<body>`, ett `<h1>`, klickbar `tel:` (utom `utanTelefon`), telefonnumret synligt.
- Fasta eller absoluta menyer överst: `top:var(--sbk-top)` så att bannern inte täcks (kontroll.py stoppar annars).
- Alla knappar har en riktig länk (tel:, bokningslänk, #ankare, Google Maps). Tryckytor minst 44 px på mobil. Ingen text under 13 px.
- Ingen sidledsscroll på 360 px. Rubriker får plats (använd clamp()).
- Animationer bara transform/opacity, av vid prefers-reduced-motion. Inga ramverk (GSAP, Three.js). Sidan ska kännas klar under 2 s på mobil.
- Använd inte klassnamnen `sbk-*` eller id:na `sheet`, `yes`, `ring`, `talk`, `openP`, `openP2`, `closeP` – de hör till säljkitet.

## Bilder
- Aldrig kundens bilder utan skriftligt lov, aldrig bilder hämtade från andra sajter, aldrig stockfoton.
- Utan egna bilder bär typografi, färg, CSS och SVG sidan. Det räcker för en premiumkänsla.
- Genererade bilder får bara visa miljö eller material (mjöl, verktyg, trä), aldrig personer, lokaler eller arbeten som ser ut att vara företagets. Då står "Exempelbilder – era egna bilder läggs in när ni sagt ja." synligt nära bilden. Spara under `<slug>/bilder/`, högst 300 kB styck.
- `stalgarden.html` – Stålgården Bilservice, Sandviken (påhittad verkstad). Barlow Condensed + Inter, betonggrått och signalorange, regnummerskylt i bokningen. Visar att verkstad ska kännas helt annorlunda än bageri och barberare.

## Lärdomar från första dagen (17 dec, 8 sidor)
- **Ingen mailto i sida.html.** kontroll.py stoppar mottagarens e-post även inuti en `mailto:`-href. Använd tel:, kartlänk och (om den finns) bokningslänk. Skriv därför aldrig en svaghet vars förbättring är "Den nya öppnar mejlet" – den blir osann.
- **Telefonnummer med mellanslag i kallor/svagheter** ("tel:076-022 66 70", inte "tel:0760226670") – tio siffror i rad stoppas av bygg.py:s ID-nummerspärr.
- **En lyft-lead behöver befintligSajt.poang ≥ 3.** Bygg aldrig den personliga sidan innan poängen är kontrollerad (Lindström Barbershop byggdes i onödan).
- **Byggordning som fungerade:** 3 research-agenter (Reco + Firecrawl, ca 20 krediter var) → leveransfiler i scratch → huvudsessionen sätter variant/test/psDatum → en bygg-agent per 1–2 leads med tilldelat rubriktypsnitt och hero-namn (så att kopiespärren inte krockar mellan parallella agenter) → en gemensam kontroll.py och kontaktark med dator+mobil bredvid varandra.
- Typsnitt: `npm pack @fontsource/<namn>` fungerar från molnet; kopiera woff2 till `<slug>/f/`.
