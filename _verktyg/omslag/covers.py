#!/usr/bin/env python3
"""Användning: python3 covers.py  (lägg till en post i COVERS för varje ny artikel; handle = artikelns handle).
Bilder i bilder/ (riktiga kundbilder med ja + påhittade exempel). Resultat: omslag-<handle>.jpg 1600x900, laddas upp som artikelns bild.
Renderar artikelomslag 1600x900 för Hemsidetips i SveBlush v11-stil (svart, vitt, köpgrönt)."""
import pathlib
from playwright.sync_api import sync_playwright

D = pathlib.Path(__file__).resolve().parent
F = str(D / 'f') + '/'
BILD = D / 'bilder'

BASE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:In;font-weight:400;src:url(file://%(f)sinter-latin-400-normal.woff2)}
@font-face{font-family:In;font-weight:600;src:url(file://%(f)sinter-latin-600-normal.woff2)}
@font-face{font-family:In;font-weight:700;src:url(file://%(f)sinter-latin-700-normal.woff2)}
@font-face{font-family:In;font-weight:800;src:url(file://%(f)sinter-latin-800-normal.woff2)}
*{box-sizing:border-box;margin:0;padding:0}
body{width:1600px;height:900px;overflow:hidden;background:#050505;font-family:In,sans-serif;color:#fff;position:relative}
.glow{position:absolute;inset:0;background:radial-gradient(60%% 70%% at 88%% 18%%,rgba(47,224,111,.16),transparent 60%%),radial-gradient(50%% 60%% at 10%% 100%%,rgba(255,255,255,.06),transparent 60%%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:80px 80px;mask-image:radial-gradient(70%% 70%% at 70%% 40%%,#000,transparent)}
.txt{position:absolute;left:90px;top:0;bottom:0;width:560px;display:flex;flex-direction:column;justify-content:center}
.chip{align-self:flex-start;display:flex;align-items:center;gap:10px;font-weight:600;font-size:22px;color:#cfcfcf;border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:10px 20px;margin-bottom:34px}
.chip:before{content:"";width:10px;height:10px;border-radius:50%%;background:#2fe06f}
h1{font-weight:800;font-size:92px;line-height:.98;letter-spacing:-.05em}
h1 span{color:#2fe06f}
.sub{font-size:28px;color:#a9a9a9;margin-top:26px;line-height:1.35}
.logo{position:absolute;left:90px;bottom:64px;display:flex;align-items:center;gap:12px;font-weight:800;font-size:26px;letter-spacing:-.02em}
.logo i{width:40px;height:40px;border-radius:11px;background:#fff;color:#000;display:grid;place-items:center;font-style:normal;font-size:24px}
.frame{position:absolute;border-radius:20px;background:#0b0b0d;padding:12px;box-shadow:inset 0 0 0 1.5px #2a2a2e,0 60px 120px -30px rgba(0,0,0,.95)}
.bar{height:30px;display:flex;align-items:center;gap:8px;padding:0 8px 12px}.bar i{width:11px;height:11px;border-radius:50%%;background:#2c2c30}
.bar span{flex:1;margin-left:12px;height:22px;border-radius:7px;background:#18181b;font:500 13px/22px In;color:#8a8a8a;padding:0 10px}
.scr{border-radius:10px;overflow:hidden;background:#111}.scr img{width:100%%;height:100%%;object-fit:cover;object-position:top;display:block}
.phone{position:absolute;border-radius:40px;background:#0b0b0d;padding:10px;box-shadow:inset 0 0 0 1.5px #2a2a2e,0 50px 100px -20px rgba(0,0,0,.95)}
.phone .scr{border-radius:31px;height:100%%}
.card{position:absolute;background:rgba(18,18,20,.94);border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:26px 30px;box-shadow:0 40px 80px -20px rgba(0,0,0,.9);backdrop-filter:blur(10px)}
.lab{position:absolute;font-weight:700;font-size:20px;padding:8px 16px;border-radius:999px;background:rgba(0,0,0,.8);border:1px solid rgba(255,255,255,.18)}
.ok{color:#2fe06f}.no{color:#ff7a7a}
</style></head><body><div class="glow"></div><div class="grid"></div>
<div class="txt"><span class="chip">%(chip)s</span><h1>%(h1)s</h1><p class="sub">%(sub)s</p></div>
<div class="logo"><i>S</i>SveBlush</div>
%(art)s
</body></html>"""


def img(n):
    return f'<img src="file://{BILD}/{n}">'


def laptop(n, x, y, w, h, url):
    return f'<div class="frame" style="left:{x}px;top:{y}px;width:{w}px"><div class="bar"><i></i><i></i><i></i><span>{url}</span></div><div class="scr" style="height:{h}px">{img(n)}</div></div>'


def phone(n, x, y, w, h, rot=0):
    return f'<div class="phone" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)"><div class="scr">{img(n)}</div></div>'


COVERS = {
    'vad-kostar-en-hemsida-for-foretag': dict(chip='Kalkylator 2027', h1='Vad kostar <span>en hemsida?</span>', sub='Räkna på tre år: själv, byrå eller fast pris.',
        art='<div class="card" style="left:720px;top:120px;width:780px;padding:40px 46px"><div style="font-size:22px;color:#a9a9a9;font-weight:600">Totalt på 3 år, exkl. moms</div><div style="font-size:17px;color:#7d7d7d;margin-top:4px">Räkneexempel med 6 ändringar per år</div>'
            + ''.join(f'<div style="margin-top:30px"><div style="display:flex;justify-content:space-between;font-size:26px;font-weight:700"><span>{n}</span><span>{v}</span></div><div style="height:22px;border-radius:999px;background:#1d1d21;margin-top:12px;overflow:hidden"><div style="height:100%;width:{w}%;border-radius:999px;background:{c}"></div></div></div>'
                      for n, v, w, c in (('Göra själv', '30 502 kr', 74, '#e6e6e6'), ('Fastprisbyrå', '31 450 kr', 76, '#e6e6e6'), ('Större byrå', '41 450 kr', 100, '#e6e6e6'), ('SveBlush', '30 354 kr', 73, '#2fe06f')))
            + '</div>'),
    'behover-foretaget-en-hemsida-om-jag-har-facebook': dict(chip='Sociala medier', h1='Räcker <span>Facebook?</span>', sub='Vad en egen sida gör som flödet inte kan.',
        art='<div class="phone" style="left:760px;top:150px;width:300px;height:620px;transform:rotate(-5deg)"><div class="scr" style="background:#16161a;padding:24px 18px">'
            + ''.join(f'<div style="height:{h}px;border-radius:14px;background:#24242a;margin-bottom:14px"></div>' for h in (54, 190, 26, 26, 190, 26))
            + '</div></div><span class="lab" style="left:790px;top:110px">Socialt flöde</span>'
            + phone('sb-ex-ny-m.jpg', 1140, 120, 320, 660, 4) + '<span class="lab ok" style="left:1210px;top:80px">✓ Egen sida</span>'),
    'hemsida-for-bilverkstad': dict(chip='Branschguide', h1='Hemsida för <span>verkstad</span>', sub='Telefon, tider och tjänster som syns direkt.',
        art=laptop('ver-d.jpg', 690, 130, 820, 520, 'stalgardenbil.se') + phone('ver-m.jpg', 1310, 360, 230, 470, 3)),
    'google-foretagsprofil-skapa-gratis': dict(chip='Lokal synlighet', h1='Google-<br><span>profilen</span>', sub='Gratis, och den första kunden ofta ser.',
        art='<div class="frame" style="left:720px;top:130px;width:780px;height:640px;padding:0;overflow:hidden;background:#101114">'
            '<div style="position:absolute;inset:0;background:#15171b;background-image:linear-gradient(28deg,transparent 46%,#23262c 46%,#23262c 50%,transparent 50%),linear-gradient(-62deg,transparent 60%,#20232a 60%,#20232a 63%,transparent 63%),linear-gradient(90deg,transparent 30%,#1d2026 30%,#1d2026 32%,transparent 32%),linear-gradient(0deg,transparent 64%,#1d2026 64%,#1d2026 66%,transparent 66%)"></div>'
            '<div style="position:absolute;left:330px;top:150px;width:74px;height:74px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#2fe06f;box-shadow:0 0 0 14px rgba(47,224,111,.18)"></div>'
            '<div class="card" style="left:40px;top:330px;width:560px;position:absolute"><div style="font-size:32px;font-weight:800;letter-spacing:-.02em">Stålgården Bilservice</div><div style="font-size:20px;color:#a9a9a9;margin-top:4px">Bilverkstad · Sandviken · <span class="ok">Öppet nu</span></div>'
            '<div style="display:flex;gap:12px;margin-top:22px">' + ''.join(f'<span style="flex:1;text-align:center;border:1px solid rgba(255,255,255,.18);border-radius:999px;padding:12px 0;font-weight:700;font-size:19px">{t}</span>' for t in ('Ring', 'Vägbeskrivning', 'Webbplats')) + '</div></div></div>'
            '<span class="lab" style="left:740px;top:790px;font-size:16px;color:#9a9a9a">Påhittat exempel</span>'),
    'hemsida-for-dackverkstad': dict(chip='Branschguide', h1='Hemsida för <span>däckverkstad</span>', sub='Däckbyte, däckhotell och säsongstider i mobilen.',
        art=phone('ver-m.jpg', 880, 90, 330, 700, -4) +
            '<div class="card" style="left:1170px;top:250px;width:340px"><div style="font-size:18px;color:#a9a9a9;font-weight:600">Inför säsongen</div>'
            + ''.join(f'<div style="display:flex;justify-content:space-between;font-size:24px;font-weight:700;padding:14px 0;border-top:1px solid rgba(255,255,255,.1)"><span>{a}</span><span class="ok">✓</span></div>' for a in ('Boka däckbyte', 'Däckhotell', 'Öppettider', 'Ring direkt'))
            + '</div>'),
    'ar-min-hemsida-mobilanpassad': dict(chip='Gratis test', h1='Funkar sidan i <span>mobilen?</span>', sub='Så testar du på två minuter.',
        art=phone('sb-ex-fore-m.jpg', 780, 160, 300, 620, -4) + '<span class="lab no" style="left:850px;top:112px">✕ Före</span>'
            + phone('sb-ex-efter-m.jpg', 1150, 120, 320, 660, 4) + '<span class="lab ok" style="left:1230px;top:72px">✓ Efter</span>'),
    'hemsida-for-stadfirma': dict(chip='Branschguide', h1='Hemsida för <span>städfirma</span>', sub='8 saker som ska finnas med, med RUT-pris.',
        art='<div class="card" style="left:760px;top:110px;width:700px;padding:34px 40px"><div style="font-size:22px;color:#a9a9a9;font-weight:600;margin-bottom:10px">Checklista</div>'
            + ''.join(f'<div style="display:flex;gap:18px;align-items:center;font-size:27px;font-weight:700;padding:15px 0;border-top:1px solid rgba(255,255,255,.09)"><span style="width:34px;height:34px;border-radius:10px;background:#2fe06f;color:#04140a;display:grid;place-items:center;font-size:20px;flex:none">✓</span>{t}</div>'
                      for t in ('En rad per tjänst', 'Orterna ni städar i', 'Pris före och efter RUT', 'Så funkar rutavdraget', 'Boka på några tryck', 'F-skatt och försäkring', 'Omdömen med källa', 'Samma uppgifter överallt'))
            + '</div>'),
    'vad-kostar-en-reklamvideo-for-foretag': dict(chip='Video 2027', h1='Vad kostar en <span>reklamvideo?</span>', sub='Från filmteam till animerat under 1 000 kr.',
        art=phone('sb-video-mdcards-poster.jpg', 830, 130, 310, 640, -5) + phone('sb-video-tcgswap-poster.jpg', 1170, 100, 320, 660, 4)
            + '<div class="card" style="left:1040px;top:700px;width:330px;padding:20px 26px"><div style="font-size:18px;color:#a9a9a9;font-weight:600">Animerad video</div><div style="font-size:44px;font-weight:800;letter-spacing:-.03em">från 799 kr</div></div>'),
    'produktvideo-for-webbshop': dict(chip='Video för webbshop', h1='Produktvideo <span>som säljer</span>', sub='Vad den ska visa, och vad den kostar.',
        art=laptop('sb-mdcards-dator.jpg', 700, 120, 820, 500, 'mdcards.se')
            + '<div style="position:absolute;left:1066px;top:330px;width:128px;height:128px;border-radius:50%;background:rgba(47,224,111,.95);display:grid;place-items:center;box-shadow:0 0 0 18px rgba(47,224,111,.18),0 30px 60px -10px rgba(0,0,0,.8)"><div style="width:0;height:0;border-left:44px solid #04140a;border-top:28px solid transparent;border-bottom:28px solid transparent;margin-left:12px"></div></div>'
            + '<div class="card" style="left:760px;top:690px;width:700px;padding:18px 22px;display:flex;gap:16px;align-items:center"><span style="font-size:18px;color:#a9a9a9;font-weight:600;width:120px">Produkt-galleri</span>'
            + ''.join(f'<span style="flex:1;height:84px;border-radius:12px;background:{b};display:grid;place-items:center;font-weight:800;font-size:26px;color:{c}">{t}</span>' for t, b, c in (('Bild', '#24242a', '#8a8a8a'), ('▶ Video', '#2fe06f', '#04140a'), ('Bild', '#24242a', '#8a8a8a'), ('Bild', '#24242a', '#8a8a8a')))
            + '</div>'),

    'wix-fastpris-eller-webbyra': dict(chip='Jämförelse 2027', h1='Wix, fastpris <span>eller byrå?</span>', sub='Räkna på år 2, inte bara på bygget.',
        art=phone('sb-ex-ny-m.jpg', 690, 140, 300, 620, -6)
            + '<div class="card" style="left:1020px;top:150px;width:520px;padding:26px 28px">'
            + '<div style="font-size:20px;color:#a9a9a9;font-weight:600;margin-bottom:18px">Kostnad per år, exkl. moms</div>'
            + ''.join(f'<div style="display:flex;align-items:center;gap:14px;margin:0 0 16px"><span style="width:130px;font-size:22px;font-weight:700;color:#fff">{n}</span><span style="flex:1;display:flex;flex-direction:column;gap:6px"><span style="height:18px;width:{a}%;border-radius:9px;background:#3a3a42"></span><span style="height:18px;width:{b}%;border-radius:9px;background:{c}"></span></span></div>' for n, a, b, c in (('Wix', 8, 9, '#2fe06f'), ('Fastpris', 36, 25, '#2fe06f'), ('Byrå', 100, 27, '#2fe06f')))
            + '<div style="display:flex;gap:22px;margin-top:8px;font-size:18px;color:#a9a9a9"><span><b style="display:inline-block;width:14px;height:14px;border-radius:4px;background:#3a3a42;margin-right:8px"></b>År 1</span><span><b style="display:inline-block;width:14px;height:14px;border-radius:4px;background:#2fe06f;margin-right:8px"></b>År 2</span></div>'
            + '</div>'
            + '<div class="card" style="left:1080px;top:600px;width:400px;padding:20px 24px;text-align:center"><div style="font-size:18px;color:#a9a9a9;font-weight:600">Det som avgör</div><div style="font-size:34px;font-weight:800;color:#fff;margin-top:6px">Ändringar per år</div></div>'),

}

with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={'width': 1600, 'height': 900})
    import os
    only=os.environ.get('ENDAST')
    for h, c in COVERS.items():
        if only and h!=only: continue
        html = BASE % dict(f=F, **c)
        (D/'ut').mkdir(exist_ok=True); (D / 'ut' / f'{h}.html').write_text(html)
        p.goto((D / 'ut' / f'{h}.html').as_uri())
        p.wait_for_timeout(500)
        (D/'ut').mkdir(exist_ok=True); p.screenshot(path=str(D / 'ut' / f'omslag-{h}.jpg'), type='jpeg', quality=88)
        print('ok', h)
    b.close()
