# SveBlush sociala medier (stil B "Ren redaktion")

Elliot valde stil B 7 dec 2026: ljus #f6f4ef, bläck #111214, blå accent #2b50ff, rubriker DM Serif Display, text Inter.

Installera i den här mappen (en gång per session):
    npm i @fontsource/inter @fontsource/space-grotesk @fontsource/dm-serif-display @fontsource/jetbrains-mono three@0.170.0
    pip install playwright --break-system-packages && python3 -m playwright install chromium   # om det saknas

- `python3 gen.py B` ritar profil, banner, inlägg 1080x1350 och pins 1000x1500 till ut/. Ändra texterna i assets() för nya inlägg.
- `python3 rend.py B full` renderar 3D-videon (v3d.html, three.js) till ut/video_B.mp4, 12,5 s, 1080x1920. Texterna står i renderAt() i v3d.html.
- Reels kräver ljudspår: `ffmpeg -i in.mp4 -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=48000 -shortest -c:v copy -c:a aac out.mp4`
- Publiceringsfiler läggs i media/some/ i repot (blir https://forslag.sveblush.shop/media/some/<fil>) så att Instagram, Facebook och Pinterest kan hämta dem.
- 11 dec: `python3 rend.py B full v3d_myt.html 10` renderar format D (myt mot sanning, frisör) till ut/video_B_v3d_myt.mp4 (ca 5 min – kör i bakgrunden, Bash-gränsen är 2 min). Test: `rend.py B test <sida> <sek>` ger 7 bildrutor. Kroken ska synas fullt på bildruta 0 (cap(..., instant=true)).
- Ljud utan röstklipp: `python3 ljud.py ut/sfx.wav 10 "whoosh:0,thud:.05,scratch:.9,ding:4.35,pop:7.7"` ger syntetiska effekter (inga upphovsrättsskyddade ljud), lägg på med `ffmpeg -i video.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -shortest ut.mp4`.
- gen.py: `ONLY=inlagg_myt,pin_frisor python3 gen.py B` ritar bara de namngivna bilderna.
- 14 dec: `python3 rend.py B full v3d_lista.html 10` renderar format E-videon (5 saker-checklista, städ: kort med röd ? vänds till blå bock, telefon med Exempelstäd). Karusellen: `ONLY=kar_stad_1,...,kar_stad_7,pin_stad python3 gen.py B` (funktionen kar() i assets() ger en numrerad bild med kort "Så kan det se ut").
- 16 dec: `python3 rend.py B full v3d_fore.html 10` renderar format B (före/efter, elektriker): telefonen visar en rörig social sida (Exempel), tre röda ×-kort, snurrar ett varv och visar en ren sida, korten vänds till blå bock. Bilder: `ONLY=inlagg_el,pin_el python3 gen.py B`. Full rendering tar ca 4 min (kör med nohup i bakgrunden).
