---
version: 1
namn: Arts TCG, Borås
beskrivning: En svart monter där deras graderade PSA-kort ligger överst under blått ljus, och förseglat i lager står i hyllrader – för att deras dyraste varor i dag inte syns på startsidan.
farger:
  grund: "#0b0c10"
  yta: "#14161d"
  text: "#f4f5f8"
  dampad: "#a3a8b8"
  accent: "#3d6bff"
  pa-accent: "#ffffff"
typsnitt:
  rubrik: "Unbounded, 700, tracking -0.03em"
  brod: "Instrument Sans, 17 px, radlängd ca 65 tecken"
radie: "6 / 14 / 999 px"
---

## Utgångsläge
- Det självklara valet för en Pokémonbutik vore: mörkblått eller lila, holografisk regnbåge, pokébollar och ett rutnät av lika stora produktkort (så ser deras nuvarande Horizon-tema och de flesta kortbutiker ut).
- Vi går ifrån det därför att: deras dyraste varor är graderade PSA-kort (upp till 11 490 kr i lager 17 dec), och de syns inte alls på startsidan. Det som skiljer Arts TCG från en vanlig leksaksbutik är samlarkorten i plast med betyg.
- Huvuddraget (samma som `personlig.drag`): graderade kort i belyst monter med etiketten som produktkort.

## Färger
Grunden är monterns svarta botten (#0b0c10), för att korten ska bära färgen. Accenten är montrarnas kalla blå ljus (#3d6bff) och bär knappar och prislänkar. Guldet ur loggan används bara i betygssiffran i montern.

## Typografi
Unbounded (bred, rund, samlarkänsla) bara för rubriker och betygssiffror, clamp(30px, 7vw, 64px) för h1. Instrument Sans i brödtext 17 px. Aldrig versaler i brödtext, högst två vikter per typsnitt.

## Layout
1. Hero: vad de säljer, var, fri frakt-gränsen och två knappar. Till höger (under på mobil) ett graderat kort i monterglas – sidans enda rörelse: ett ljussvep över glaset en gång.
2. Montern: de tre graderade korten i lager, var och en som etikett med namn, set, betyg och pris.
3. Förseglat i lager: hyllrader per sort (Booster Boxar, ETB, Bundles och kollektioner, Paket), i lager först, förhandsbokning märkt.
4. Slut just nu: en hopfälld rad med det som är slutsålt, så att det inte möter besökaren först.
5. Hämta i Borås: adress, telefon, Instagram, upphämtning enligt överenskommelse.

## Komponenter
Primärknapp blå med vit text, 48 px hög, radie 999 px; sekundär med blå kant. Hover: lyfts 2 px. Fokus: 3 px vit ring. Tryck: ned 1 px. Hyllrader: namn vänster, pris höger, hela raden en länk till produkten i deras nuvarande butik.

## Text
Deras röst (vi), kort. "Förseglat och graderat, skickat i hela Sverige." "Hämta hos oss på Trandaredsgatan 6 – säg till innan." "Slut just nu – följ oss på Instagram för nästa släpp." Undviker: "Sveriges bästa", "brinner för", utropstecken.

## Bilder
Inga. Deras produktbilder används inte utan lov. Kortens monter, etiketter och hyllor är ren CSS. Inga Pokémon-figurer eller loggor, bara produktnamnen i text.

## Mobil
390/360 px: h1, ingress, knappar i full bredd, sedan montern. Telefonen klickbar i menyn högst upp. Hyllraderna bryter namnet på två rader, priset står kvar till höger.

## Kända luckor
- Har ni en butik där man kan gå in, eller är det bara upphämtning enligt överenskommelse?
- Kommer ni sälja lösa singelkort i shoppen (Instagram-bion säger singelkort, shoppen har inga ograderade)?
- Vill ni köpa in kort från kunder (kategorin "Sälj dina kort" finns men är tom)?
