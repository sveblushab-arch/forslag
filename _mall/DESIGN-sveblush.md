---
version: 1
namn: SveBlush – sveblush.shop (tema v11, live 17 dec 2026)
beskrivning: Svart, vitt och en köpgrön accent. Sajten säljer hemsidor och videor åt småföretag och visar riktiga byggen (MDcards, TCGSwap) och märkta exempel i dator- och mobilramar. Allt annat håller tillbaka så att arbetet syns.
farger:
  grund: "#050505"
  kort: "#0e0e10"
  kort-2: "#141416"
  text: "#ffffff"
  brodtext: "#d4d4d4"
  dampad: "#9a9a9a"
  linje: "rgba(255,255,255,.12)"
  kop: "#2fe06f"        # bara köp- och kontaktknappar, CTA-rutor och små statusprickar
  pa-kop: "#04140a"
  cta-ruta: "#121315"   # artiklarnas mörka CTA-ruta, kant rgba(255,255,255,.16)
typsnitt:
  alla: "Inter 400/600/700/800"
  rubrik: "Inter 800, tracking -0.03em till -0.045em, clamp(34px,5vw,64px) på sidrubriker"
  underrubrik: "Inter 700, clamp(24px,2.6vw,32px) till clamp(30px,4.4vw,56px)"
  brod: "Inter 400, clamp(17px,1.5vw,19px), radlängd max 760 px"
radie:
  stor: "18px (--sx-r: kort, ramar)"
  mellan: "12–16px"
  piller: "999px (etiketter och små knappar)"
---

## Översikt
En mörk, lugn byråsajt där färgen kommer från arbetet i ramarna, inte från sajten själv. Grön betyder alltid "nästa steg" och används inte som dekor.

## Färger
- Grunden är nästan svart (#050505), kort ett steg ljusare (#0e0e10, #141416). Linjer är vita med 12 % opacitet.
- Köpgrönt #2fe06f med mörk text #04140a. En grön knapp per skärm.
- Aldrig lila eller gradienttext. Ljusa rutor i artiklar blir oläsliga på temat: använd CTA-rutan #121315.

## Typografi
- Ett typsnitt, Inter. Hierarki med vikt och storlek, inte med färg.
- Rubriker med negativ tracking (-0.03 till -0.045em), aldrig under -0.045em. Etiketter i versaler får +0.08em.

## Layout
- Innehållsbredd 900 px för sektioner, 760 px för läsbar text. Lika vänster- och högerkant.
- Varje sida: meny (sx-top), hero med en mening om vad sidan säljer, innehåll, mörk slut-CTA, sidfot (sx-foot).
- Exempelbilder alltid i ramar: `.sx-frame` (dator) och `.sx-phone` (mobil). Påhittade exempel märks "påhittat exempel".

## Komponenter
- Knappar: primär = köpgrön fylld; sekundär = kontur med linjefärg. Hover lyfter 2 px eller byter kantfärg, inga skuggor med glöd.
- Etikett (`.sx-kick`): pillerform med grön prick. Högst en per sida (heron), aldrig ovanför varje sektion.
- Prisrutor (`.sx-price`), FAQ (`.sx-faq`), före/efter (`.sx-ba`), formulär (`.sx-form`), mobilrad (`.sx-bar`).

## Rörelse
- Bara transform och opacity. `.sx-in` glider in 18 px en gång när den syns. Av vid prefers-reduced-motion.

## Text
- Rak, kort, svensk. Priser alltid exkl. moms. Inga påståenden som inte går att belägga ("Sveriges största" aldrig).
- Riktiga kunder bara med skriftligt ja (MDcards, TCGSwap). Inga citat utan separat ja.

## Kända luckor
- Sidfotens länk "Your Privacy Choices" går till en opublicerad sida (404).
- Shopifys cookie-ruta täcker en del av första skärmen på mobil.
