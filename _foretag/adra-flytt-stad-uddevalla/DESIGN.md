---
version: 1
namn: Adra Flytt & Städ, Uddevalla
beskrivning: Sidan är en brun flyttkartong tejpad med mörkblått, och mitt på kartongen sitter en kvm-väljare som visar Adras egna från-priser, eftersom de prissätter flyttstädning per kvadratmeter.
farger:
  grund: "#b98d5e"      # wellpappens bruna, materialet i varje flytt
  yta: "#d6b78c"        # ljusare kartong för lock och etiketter
  text: "#1b1a17"       # 5,8:1 mot grunden, 8,6:1 mot ytan
  dampad: "#2e251b"     # mörkbrun, 5,0:1 mot grunden
  accent: "#1d2f4f"     # mörkblå tejp, tar upp blått från deras nuvarande sajt
  pa-accent: "#ffffff"  # 13:1 mot accenten
typsnitt:
  rubrik: "Familjen Grotesk, 700, tracking -0.03em"
  brod: "Inter, 17 px, radlängd 60–70 tecken"
radie: "3 px, kartong har raka hörn"
---

## Utgångsläge
- Det självklara valet för den här branschen vore: vit sida, blå lastbil i heron, tre ikonkort för flytt, städ och dödsbo.
- Vi går ifrån det därför att: Adra prissätter flyttstädning i kvadratmeter, från 2 600 kr för 0–39 kvm till 3 800 kr för 90–99 kvm. Kunden vet sin kvm, så sidan låter dem välja den direkt på kartongen.
- Huvuddraget (samma text som `personlig.drag` i data.json): kvm-väljare på flyttkartong.

## Färger
Kartongbrun grund för att det är materialet varje flytt består av; mörkblå accent som tejpen som håller ihop kartongen och som knyter an till deras nuvarande blå. Accenten används bara på knappar, tejpremsor och vald kvm-knapp.

## Typografi
Familjen Grotesk bär rubriker och stora priser som en tryckt kartongmärkning, clamp(34px, 7vw, 76px) för H1 och clamp(28px, 4.4vw, 46px) för H2. Inter bär brödtext, 15–17 px, aldrig under 14 px. Versaler bara i korta etiketter med spärrning. Högst två vikter per typsnitt.

## Layout
1. Meny (logotyp, Priser, Tjänster, Frågor, ring-knapp).
2. Hero: H1, betyg 4,7 på Reco, ring-knapp, stämpeln "20 % rabatt på städningen när vi flyttar er".
3. Sidans enda moment: kvm-väljaren på en kartongyta med tejp. Välj storlek, priset byter med en kort transform/opacity-övergång.
4. Tillägg som etikettlista.
5. Övriga tjänster som packlista med kryssrutor.
6. Vanliga frågor.
7. Kontakt: öppettider, adress, kartlänk, två nummer.

## Komponenter
- Primär knapp: mörkblå, vit text, 48 px hög, hover lyfter 2 px, fokus med 3 px gräddvit ring och mörk kant, tryck sjunker tillbaka.
- Sekundär knapp: transparent med 2 px mörk kant.
- Kvm-väljare: radiogrupp med knappar (piltangenter flyttar valet), vald knapp mörkblå.
- Prislista: stora siffror i Familjen Grotesk, "från" i liten text före.
- Öppettider: rader med streckad linje mellan dag och tid.

## Text
Vi-röst, kort. Exempel:
- "Välj hur stor bostaden är, så ser ni vad flyttstädningen kostar."
- "Flyttar vi er får ni 20 % rabatt på städningen."
- "Ring oss vardagar 07–18 eller lördag 10–16."
Vi undviker: "sömlöst", "skräddarsytt", "i världsklass", "15+ år", påhittade RUT-belopp.

## Bilder
Inga bilder. Kartongen görs i CSS (gradienter för fiber och vågräfflor), tejpen är CSS-remsor, stämpeln är text med kant och rotation.

## Mobil
Vid 390 och 360 px: menyn visar bara logotyp och ring-knapp. Heron staplas, ring-knappen i full bredd högst upp. Kvm-knapparna lägger sig i två kolumner, priset under. Alla tryckytor minst 48 px.

## Kända luckor
- Vilken lördagstid gäller, 10–16 som på er sajt eller 11–14 som på Reco?
- Vilken adress ska stå, Gräskärrsvägen 19A eller Aftonbrisvägen 8 B?
- Gäller från-priserna före eller efter RUT-avdrag?
- Har ni egna bilder på bilar och personal som vi får använda?
