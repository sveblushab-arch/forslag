# Hemsida med levande 3D-scroll: så görs den

Förlaga: `exempel/kaffebar/` (Skymning Kaffebar, påhittat företag). Kundens produkt följer med ned genom sidan, vrids medan man scrollar och landar i ett stort ögonblick (här: mjölk som stänker).

## Principen
Inget 3D räknas ut i besökarens telefon. Allt är path-tracat i Blender i förväg och sparat som WebP-rutor med genomskinlig bakgrund. `scen.js` väljer bara vilken ruta som ska ritas och var, efter hur långt man har scrollat. Därför ser glaset ut som glas även på en billig telefon.

Tre slags rutor:
| Del | Vad | Antal |
|---|---|---|
| a00–a47 | produkten ett helt varv (går att dra runt i första skärmen) | 48 |
| b00–… | det stora ögonblicket, bild för bild | 25–35 |
| bona, is | småsaker som svävar, ett varv i ett ark | 24–32 |

A och B är tagna med samma kamera och samma avstånd. Därför syns inte skarven när koppen landar och scenen byter från A till B.

## Arbetsgång för en ny kund
1. **Välj produkten och ögonblicket.** Ett föremål som är kundens, och en händelse som visar varför det är bra. Exempel: däck som landar i vatten, tårta som glaseras, klocka som plockas isär. En händelse per sida, inte fler.
2. **Modellera i `lib.py`.** Runda saker görs med `lathe()` (en profil som snurras). Kundens egen produkt: be om 3D-fil eller foton från flera håll. Etikett och tryck läggs som bild på ytan.
3. **Titta på en ruta** med låg kvalitet mot både ljus och mörk bakgrund (`prov.py`) innan något räknas på riktigt.
4. **Simulera vätskan** (`sim.py`). Prova på upplösning 64 (20 sekunder), välj styrka, räkna sedan på 125. Styrkan ändras med upplösningen, så titta igen innan alla rutor renderas. Stänket ska vara lågt framför produkten, annars täcks den.
5. **Rendera:** `a.py` (varvet), `b.py` (ögonblicket), `smatt.py` (småsaker).
6. **Packa:** `packa.py` gör WebP i två storlekar (dator och mobil), ark för småsakerna och skriver måtten i `scen.js`.
7. **Bygg sidan** med egna färger, typsnitt, text och ordning. Kopiera inte kafésidans utseende till en annan kund. Det som återanvänds är `scen.js` och metoden.

## Köra
```
B=blender   # riktiga Blender 5.x. pip-paketet bpy och Ubuntus blender kraschar på vätska.
export ARB=/tmp/k                      # arbetsmapp, lägg img/skum.jpg (latte-ytan) i $ARB/img
$B -b -P sim.py -- 125 $ARB/k125 36 7.6
$B -b -P a.py -- $ARB/ut 1600 18 48 > $ARB/box.txt
$B -b -P b.py -- $ARB/k125.blend $ARB/B 1120 14 0 $(seq 9 30) 32 34 36
$B -b -P smatt.py -- bona $ARB/ut 300 24 32
$B -b -P smatt.py -- is $ARB/ut 320 32 24
python3 packa.py $ARB/B 9 36 24
```
I molnmiljön: blender.org är spärrat. Officiella Blender hämtas ur Docker-avbilden `linuxserver/blender` (`hamta_blender.py`).

## Fällor vi gick i
- Glas gör innehållet svart i Cycles om skuggstrålar inte släpps igenom. Lösningen står i `cup()`: Light Path, Is Shadow Ray, Transparent.
- `position:sticky` skapar ett eget lager. Text som ska ligga över 3D-duken måste ligga i en egen sticky-yta (`.ordyta`).
- I sektioner där koppen åker förbi text ska duken ligga över texten. Tvärtom blir oläsligt.
- Mjölken speglades i glasets framsida och gjorde kaffet blekt så fort koppen landade. `spegelfri()` i `b.py` tar bort just den speglingen.
- 1900 pixlar och 40 prov tog en minut per ruta. 1600 och 18 tar nio sekunder och ser likadant ut på sidan.
- Med `RUTA=1` räknar `b.py` bara om rutan runt produkten. `skarp.py` lägger in den i de färdiga bilderna.
- Subsurface i mjölken gjorde varje ruta fem gånger långsammare utan synlig skillnad.
- `?film=1` stoppar tiden så att en skärminspelning kan tas ruta för ruta: `film(sekunder, scroll)`.

## Regler
Påhittade företag märks på sidan. Genererade bilder är exempelbilder. Utskick, publicering och kundens egna bilder kräver Elliots ja.
