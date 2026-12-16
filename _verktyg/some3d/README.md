# some3d: SveBlush-inlägg i 3D-studiostil (Elliots order 16 dec 2026)

Samma visuella språk som TCGSwap-videon: mörk studio med betongvägg, ljusbalkar, en 3D-mobil som snurrar, kort som flyger ut i 3D, korn och vinjett. 12 s, 1080x1920, 30 fps.

## Kör
```
cd _verktyg/some3d && npm i            # typsnitt (DM Serif Display, Inter, Inter Tight)
python3 ljud.py ljud.wav               # ljudbädd + effekter (egen syntes, ingen upphovsrätt)
python3 render.py el dela ut/el_dela   # bransch: el vvs stad frisor bygg butik · cta: dela eller testa
ffmpeg -y -i ut/el_dela_v.mp4 -i ljud.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ut/el_dela.mp4
```
Ca 2 minuter per video. Stillbilder kommer med automatiskt.

## Tidslinje
0–1,75 krok (syns på första bildrutan) · 1,95–4,15 problemet (Google-sök, rött kort "Ingen webbplats", tryck på konkurrentens Ring) · 4,2–5,2 mobilen snurrar och visar S-loggan · 5,1–9 "Så här borde du synas" med fyra kort · 9,6–12 "Ny hemsida på 7 dagar. Betala först när du är nöjd." + uppmaning.

## Ny bransch
Lägg till ett block i CFG i social.html (krok, prob, ort, påhittade företagsnamn märkta Exempel, färger, tjänster, fyra kort). Alla företag i bild är påhittade och märkta "Exempel". Inga riktiga företag, omdömen eller siffror.
