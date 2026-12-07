# SveBlush sociala medier (stil B "Ren redaktion")

Elliot valde stil B 7 dec 2026: ljus #f6f4ef, bläck #111214, blå accent #2b50ff, rubriker DM Serif Display, text Inter.

Installera i den här mappen (en gång per session):
    npm i @fontsource/inter @fontsource/space-grotesk @fontsource/dm-serif-display @fontsource/jetbrains-mono three@0.170.0
    pip install playwright --break-system-packages && python3 -m playwright install chromium   # om det saknas

- `python3 gen.py B` ritar profil, banner, inlägg 1080x1350 och pins 1000x1500 till ut/. Ändra texterna i assets() för nya inlägg.
- `python3 rend.py B full` renderar 3D-videon (v3d.html, three.js) till ut/video_B.mp4, 12,5 s, 1080x1920. Texterna står i renderAt() i v3d.html.
- Reels kräver ljudspår: `ffmpeg -i in.mp4 -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=48000 -shortest -c:v copy -c:a aac out.mp4`
- Publiceringsfiler läggs i media/some/ i repot (blir https://forslag.sveblush.shop/media/some/<fil>) så att Instagram, Facebook och Pinterest kan hämta dem.
