import pathlib, sys
from playwright.sync_api import sync_playwright
R = pathlib.Path(__file__).resolve().parent; F = (R/"node_modules/@fontsource").as_uri()
OUT = R/"ut"; OUT.mkdir(exist_ok=True)

FONTS = f"""
@font-face{{font-family:Inter;font-weight:400;src:url({F}/inter/files/inter-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url({F}/inter/files/inter-latin-600-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:800;src:url({F}/inter/files/inter-latin-800-normal.woff2)}}
@font-face{{font-family:SG;font-weight:700;src:url({F}/space-grotesk/files/space-grotesk-latin-700-normal.woff2)}}
@font-face{{font-family:SG;font-weight:500;src:url({F}/space-grotesk/files/space-grotesk-latin-500-normal.woff2)}}
@font-face{{font-family:DMS;font-weight:400;src:url({F}/dm-serif-display/files/dm-serif-display-latin-400-normal.woff2)}}
@font-face{{font-family:Mono;font-weight:500;src:url({F}/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2)}}
"""

T = {
 "A": dict(namn="Skymning", bg="radial-gradient(120% 90% at 75% 85%,#f2a865 0%,#e0835a 18%,#5b4a66 45%,#1b2440 80%)", ink="#fbf7f3", mu="rgba(251,247,243,.72)",
           acc="#ff8a3d", card="rgba(24,18,16,.42)", bd="rgba(255,255,255,.2)", hf="SG", hw=700, glass=True, logo_bg="#fbf7f3", logo_tx="#1b1411"),
 "B": dict(namn="Ren redaktion", bg="#f6f4ef", ink="#111214", mu="#55585f", acc="#2b50ff", card="#ffffff", bd="#e3e1da", hf="DMS", hw=400, glass=False, logo_bg="#111214", logo_tx="#f6f4ef"),
 "C": dict(namn="Elektrisk", bg="radial-gradient(70% 60% at 85% 15%,#7a3cff 0%,transparent 60%),radial-gradient(60% 60% at 10% 95%,#00c2ff55 0%,transparent 60%),#12062b", ink="#ffffff", mu="rgba(255,255,255,.72)",
           acc="#c6ff3d", card="rgba(255,255,255,.07)", bd="rgba(255,255,255,.16)", hf="SG", hw=700, glass=True, logo_bg="#c6ff3d", logo_tx="#12062b"),
}

def phone(t, w=300, rot=0):
    h = int(w*2.05)
    return f"""<div class="ph" style="width:{w}px;height:{h}px;transform:rotate({rot}deg)"><div class="scr">
      <div class="nav"><b>Exempelverkstaden</b><i></i></div>
      <div class="hero"><small>Bilverkstad i Gävle</small><h4>Service som håller hela vägen.</h4><span class="cta">Ring 026-00 00 00</span></div>
      <div class="rate">★★★★★ <span>4,8 · 112 omdömen</span></div>
      <div class="tiles"><i>Service</i><i>Däck</i><i>AC</i><i>Bromsar</i></div>
      <div class="hrs"><span>Mån–fre</span><b>07–17</b></div>
    </div><em class="tagx">Exempel</em></div>"""

def css(t):
    hf = f'"{t["hf"]}",Inter,sans-serif'
    return FONTS + f"""
*{{box-sizing:border-box;margin:0}}
body{{width:var(--w);height:var(--h);background:{t['bg']};color:{t['ink']};font-family:Inter,sans-serif;overflow:hidden;position:relative}}
.h{{font-family:{hf};font-weight:{t['hw']};letter-spacing:-.02em;line-height:1.02}}
.acc{{color:{t['acc']}}}
.mu{{color:{t['mu']}}}
.card{{background:{t['card']};border:1px solid {t['bd']};border-radius:28px;{'backdrop-filter:blur(20px);' if t['glass'] else 'box-shadow:0 20px 50px rgba(0,0,0,.08);'}}}
.logo{{display:inline-grid;place-items:center;background:{t['logo_bg']};color:{t['logo_tx']};font-family:SG;font-weight:700;border-radius:22%}}
.ph{{position:relative;border-radius:46px;background:#0c0c0f;padding:12px;box-shadow:0 40px 80px rgba(0,0,0,.35),inset 0 0 0 2px #2a2a30}}
.scr{{width:100%;height:100%;border-radius:36px;overflow:hidden;background:#fff;color:#16181d;font-family:Inter;display:flex;flex-direction:column}}
.nav{{display:flex;justify-content:space-between;align-items:center;padding:34px 18px 10px;font-size:13px}}.nav i{{width:22px;height:3px;background:#16181d;box-shadow:0 6px 0 #16181d}}
.hero{{margin:6px 12px;padding:22px 16px;border-radius:20px;background:linear-gradient(140deg,#14213d,#274690);color:#fff}}
.hero small{{opacity:.75;font-size:11px}}.hero h4{{font-family:SG;font-size:24px;line-height:1.05;margin:8px 0 14px}}
.cta{{display:inline-block;background:{t['acc'] if t['acc']!='#c6ff3d' else '#c6ff3d'};color:#111;font-weight:800;font-size:12px;padding:9px 12px;border-radius:999px}}
.rate{{margin:12px 16px 0;color:#f5a400;font-size:14px}}.rate span{{color:#555;font-size:12px}}
.tiles{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:12px}}.tiles i{{font-style:normal;background:#f1f3f8;border-radius:12px;padding:16px 10px;font-weight:600;font-size:13px}}
.hrs{{margin:4px 12px;display:flex;justify-content:space-between;background:#f1f3f8;border-radius:12px;padding:12px;font-size:13px}}
.tagx{{position:absolute;top:-14px;right:-14px;background:#fff;color:#111;font:600 13px Inter;padding:5px 10px;border-radius:999px;font-style:normal;box-shadow:0 6px 16px rgba(0,0,0,.2)}}
.pill{{display:inline-block;border:1px solid {t['bd']};border-radius:999px;padding:10px 18px;font-weight:600}}
.url{{font-family:Mono;font-weight:500}}
"""

def page(t, w, h, body):
    return f"<!doctype html><html><head><meta charset=utf-8><style>:root{{--w:{w}px;--h:{h}px}}{css(t)}</style></head><body>{body}</body></html>"

def assets(k):
    t = T[k]; A = {}
    A["profil"] = (1080,1080, f"""<div style="position:absolute;inset:0;display:grid;place-items:center"><div class="logo" style="width:620px;height:620px;font-size:430px;box-shadow:0 40px 120px rgba(0,0,0,.35)">S</div></div>""")
    A["banner"] = (1640,624, f"""<div style="position:absolute;left:110px;top:120px;width:860px">
      <div class="mu" style="font-weight:600;font-size:28px;margin-bottom:18px">SveBlush · hemsidor för företag</div>
      <div class="h" style="font-size:92px">Hemsidor som ger <span class="acc">fler kunder.</span></div>
      <div style="margin-top:30px;display:flex;gap:14px;align-items:center;font-size:26px"><span class="pill">Klar på 7 dagar</span><span class="pill">Betala när du är nöjd</span></div></div>
      <div style="position:absolute;right:150px;top:70px">{phone(t,260,6)}</div>""")
    A["inlagg1"] = (1080,1350, f"""<div style="position:absolute;left:84px;top:110px;right:84px">
      <div class="mu" style="font-size:34px;font-weight:600">Fråga dig själv</div>
      <div class="h" style="font-size:124px;margin-top:20px">Din kund googlar dig.<br><span class="acc">Vad hittar de?</span></div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;top:640px;padding:30px 36px;font-size:30px">
      <div style="display:flex;gap:16px;align-items:center;border:2px solid {t['bd']};border-radius:999px;padding:16px 24px" class="mu">⌕&nbsp; exempelverkstaden gävle</div>
      <div style="margin-top:22px;font-weight:600">Exempelverkstaden</div><div class="mu" style="font-size:26px">★ 4,8 · Bilverkstad</div>
      <div style="margin-top:8px;color:#ff6b5f;font-weight:600">Stängt · Öppnar 14:00 <span class="mu" style="font-weight:400">(fel tid)</span></div>
      <div class="mu" style="font-size:26px;margin-top:6px">Ingen webbplats</div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;bottom:90px;padding:40px;font-size:36px;line-height:1.35">
      Fel öppettider i en katalog. Ett nummer som inte går att trycka på. Ingen egen sida.<br><b>Varje sak kostar kunder.</b></div>""")
    A["inlagg2"] = (1080,1350, f"""<div style="position:absolute;left:84px;top:110px;right:84px">
      <div class="h" style="font-size:150px">7 dagar.</div>
      <div class="h acc" style="font-size:150px">4 900 kr.</div>
      <div class="mu" style="font-size:36px;margin-top:26px;font-weight:600">exkl. moms · 249 kr/mån för drift</div></div>
      <div style="position:absolute;right:90px;bottom:-140px">{phone(t,330,-8)}</div>
      <div style="position:absolute;left:84px;bottom:120px;font-size:40px;font-weight:600;width:460px;line-height:1.3">Du ser sidan först.<br>Du betalar när du är nöjd.</div>""")
    A["inlagg3"] = (1080,1350, f"""<div style="position:absolute;left:84px;top:110px;right:84px">
      <div class="mu" style="font-size:34px;font-weight:600">Gratis på 30 sekunder</div>
      <div class="h" style="font-size:118px;margin-top:20px">Hur ser din sida ut <span class="acc">i mobilen?</span></div></div>
      <div style="position:absolute;left:0;right:0;top:600px;display:flex;justify-content:center"><div class="card" style="width:420px;height:420px;border-radius:50%;display:grid;place-items:center;border-width:18px;border-color:{t['acc']}"><div style="text-align:center"><div class="h" style="font-size:130px">38</div><div class="mu" style="font-size:30px;font-weight:600">mobilbetyg</div></div></div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;bottom:90px;padding:40px">
      <div style="font-size:36px;line-height:1.35">Testa din hemsida gratis. Du får Googles mobilbetyg direkt.</div>
      <div class="url acc" style="font-size:34px;margin-top:22px">sveblush.shop/pages/sajtkoll</div></div>""")
    A["pin1"] = (1000,1500, f"""<div style="position:absolute;left:80px;top:100px;right:80px">
      <div class="mu" style="font-size:32px;font-weight:600">SveBlush · hemsidor för företag</div>
      <div class="h" style="font-size:120px;margin-top:22px">Hemsida klar på <span class="acc">7 dagar.</span></div>
      <div class="mu" style="font-size:36px;margin-top:24px;font-weight:600">4 900 kr exkl. moms · betala när du är nöjd</div></div>
      <div style="position:absolute;left:50%;bottom:-180px;transform:translateX(-50%)">{phone(t,380,0)}</div>""")
    A["pin2"] = (1000,1500, f"""<div style="position:absolute;left:80px;top:100px;right:80px">
      <div class="mu" style="font-size:32px;font-weight:600">Checklista för småföretag</div>
      <div class="h" style="font-size:104px;margin-top:22px">5 saker din hemsida <span class="acc">måste ha</span></div></div>
      <div class="card" style="position:absolute;left:80px;right:80px;top:640px;padding:46px 50px;font-size:40px;line-height:1.9">
      <div>1. Telefon som går att trycka på</div><div>2. Rätt öppettider</div><div>3. Dina omdömen</div><div>4. Vad du gör och vad det kostar</div><div>5. Karta och adress</div></div>
      <div class="url acc" style="position:absolute;left:80px;bottom:90px;font-size:32px">sveblush.shop/pages/sajtkoll</div>""")
    A["inlagg_mobil"] = (1080,1350, f"""<div style="position:absolute;left:84px;top:100px;right:84px">
      <div class="mu" style="font-size:34px;font-weight:600">Mobiltest på 10 sekunder</div>
      <div class="h" style="font-size:132px;margin-top:18px">Tummen <span class="acc">bestämmer.</span></div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;top:470px;padding:44px 46px;font-size:42px;line-height:1.3">
      <div style="display:flex;gap:22px;padding:24px 0;border-bottom:1px solid {t['bd']}"><b class="acc">1</b><span>Går numret att <b>trycka</b> på?</span></div>
      <div style="display:flex;gap:22px;padding:24px 0;border-bottom:1px solid {t['bd']}"><b class="acc">2</b><span>Syns öppettiderna utan att zooma?</span></div>
      <div style="display:flex;gap:22px;padding:24px 0;border-bottom:1px solid {t['bd']}"><b class="acc">3</b><span>Hittar kunden dit med ett tryck?</span></div>
      <div style="display:flex;gap:22px;padding:24px 0"><b class="acc">4</b><span>Går texten att läsa utan att nypa?</span></div></div>
      <div style="position:absolute;left:84px;right:84px;bottom:92px;font-size:36px;line-height:1.35">
      <b>Ett nej?</b> Vi bygger en sida för mobilen på 7 dagar.<br><span class="mu">4 900 kr exkl. moms · betala när du är nöjd</span></div>""")
    A["pin_mobil"] = (1000,1500, f"""<div style="position:absolute;left:80px;top:96px;right:80px">
      <div class="mu" style="font-size:32px;font-weight:600">Hemsida för småföretag</div>
      <div class="h" style="font-size:112px;margin-top:20px">Klarar din sida <span class="acc">mobiltestet?</span></div>
      <div class="mu" style="font-size:34px;margin-top:22px;font-weight:600;line-height:1.35">Tryckbart nummer · öppettider utan zoom · vägbeskrivning med ett tryck</div></div>
      <div class="card" style="position:absolute;left:80px;right:80px;top:575px;padding:30px 40px;font-size:36px;line-height:1.35"><b>Nej på någon punkt?</b> Ny sida på 7 dagar.<br><span class="acc" style="font-weight:600">4 900 kr exkl. moms · betala när du är nöjd</span></div>
      <div style="position:absolute;left:50%;bottom:-190px;transform:translateX(-50%)">{phone(t,380,-4)}</div>""")
    A["inlagg_tider"] = (1080,1350, f"""<div style="position:absolute;left:84px;top:100px;right:84px">
      <div class="mu" style="font-size:34px;font-weight:600">Samma företag. Olika svar.</div>
      <div class="h" style="font-size:128px;margin-top:18px">Vilken tid <span class="acc">stämmer?</span></div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;top:460px;padding:24px 46px;font-size:42px">
      <div style="display:flex;justify-content:space-between;align-items:center;padding:28px 0;border-bottom:1px solid {t['bd']}"><span class="mu">Kartan</span><b style="color:#e5483b">Stängt · öppnar 10</b></div>
      <div style="display:flex;justify-content:space-between;align-items:center;padding:28px 0;border-bottom:1px solid {t['bd']}"><span class="mu">Katalogen</span><b style="color:#e5483b">08–16</b></div>
      <div style="display:flex;justify-content:space-between;align-items:center;padding:28px 0;border-bottom:1px solid {t['bd']}"><span class="mu">Sociala sidan</span><b style="color:#e5483b">Till 18?</b></div>
      <div style="display:flex;justify-content:space-between;align-items:center;padding:34px 0 24px"><b>Din egen sida</b><b class="acc">07–17 ✓</b></div>
      <div class="mu" style="font-size:24px;text-align:right;padding-bottom:12px">Exempel – påhittat företag</div></div>
      <div style="position:absolute;left:84px;right:84px;bottom:92px;font-size:38px;line-height:1.35">
      <b>Kunden chansar inte.</b> En egen sida visar rätt tider på ett ställe.<br><span class="acc" style="font-weight:600">4 900 kr exkl. moms · betala när du är nöjd</span></div>""")
    A["pin_tider"] = (1000,1500, f"""<div style="position:absolute;left:80px;top:96px;right:80px">
      <div class="mu" style="font-size:32px;font-weight:600">Checklista inför jul och nyår</div>
      <div class="h" style="font-size:108px;margin-top:20px">Stämmer dina <span class="acc">öppettider?</span></div>
      <div class="mu" style="font-size:34px;margin-top:22px;font-weight:600">Kolla de här fem ställena innan kunden gör det</div></div>
      <div class="card" style="position:absolute;left:80px;right:80px;top:540px;padding:50px 54px;font-size:46px;line-height:2.1">
      <div><b class="acc">1</b>&nbsp; Kartan och din företagsprofil</div><div><b class="acc">2</b>&nbsp; Företagskataloger</div><div><b class="acc">3</b>&nbsp; Dina sociala sidor</div><div><b class="acc">4</b>&nbsp; Din egen hemsida</div><div><b class="acc">5</b>&nbsp; Avvikande tider i helgerna</div></div>
      <div style="position:absolute;left:80px;right:80px;bottom:100px;font-size:40px;line-height:1.4"><b>Ingen egen sida?</b> Klar på 7 dagar.<br><span class="acc" style="font-weight:600">4 900 kr exkl. moms · betala när du är nöjd</span></div>""")
    A["inlagg_myt"] = (1080,1350, f"""<div style="position:absolute;left:84px;top:100px;right:84px">
      <div class="mu" style="font-size:34px;font-weight:600">Till dig som har en salong</div>
      <div class="h" style="font-size:124px;margin-top:18px">Två myter om <span class="acc">hemsidor.</span></div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;top:470px;padding:34px 46px">
      <span style="display:inline-block;background:#e5483b;color:#fff;font:800 26px Inter;padding:8px 18px;border-radius:999px">MYT</span>
      <div class="h" style="font-size:54px;margin-top:14px;text-decoration:line-through;text-decoration-color:#e5483b;text-decoration-thickness:3px">En hemsida kostar en förmögenhet.</div>
      <div style="font-size:36px;margin-top:16px;line-height:1.3"><b class="acc">Sanning:</b> 4 900 kr exkl. moms + 249 kr/mån.</div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;top:780px;padding:34px 46px">
      <span style="display:inline-block;background:#e5483b;color:#fff;font:800 26px Inter;padding:8px 18px;border-radius:999px">MYT</span>
      <div class="h" style="font-size:54px;margin-top:14px;text-decoration:line-through;text-decoration-color:#e5483b;text-decoration-thickness:3px">Du betalar innan du sett något.</div>
      <div style="font-size:36px;margin-top:16px;line-height:1.3"><b class="acc">Sanning:</b> Du ser sidan först och betalar när du är nöjd.</div></div>
      <div style="position:absolute;left:84px;right:84px;bottom:84px;font-size:36px;line-height:1.35"><b>Klar på 7 dagar.</b> Bokning, priser och öppettider på ett ställe.<br><span class="mu">Skicka till en frisör som behöver se det här.</span></div>""")
    A["pin_frisor"] = (1000,1500, f"""<div style="position:absolute;left:80px;top:96px;right:80px">
      <div class="mu" style="font-size:32px;font-weight:600">Checklista för salonger</div>
      <div class="h" style="font-size:104px;margin-top:20px">Hemsida för frisör: <span class="acc">6 saker som ska finnas</span></div></div>
      <div class="card" style="position:absolute;left:80px;right:80px;top:560px;padding:44px 54px;font-size:42px;line-height:1.95">
      <div><b class="acc">1</b>&nbsp; Boka tid med ett tryck</div><div><b class="acc">2</b>&nbsp; Priser för klipp och färg</div><div><b class="acc">3</b>&nbsp; Rätt öppettider</div><div><b class="acc">4</b>&nbsp; Nummer som går att trycka på</div><div><b class="acc">5</b>&nbsp; Adress och vägbeskrivning</div><div><b class="acc">6</b>&nbsp; Bilder från salongen</div></div>
      <div style="position:absolute;left:80px;right:80px;bottom:96px;font-size:38px;line-height:1.4"><b>Saknas något?</b> Ny sida på 7 dagar.<br><span class="acc" style="font-weight:600">4 900 kr exkl. moms · betala när du är nöjd</span></div>""")
    def kar(nr, rubrik, text, extra=""):
        return (1080,1350, f"""<div style="position:absolute;left:84px;top:96px;right:84px;display:flex;justify-content:space-between;align-items:center">
      <span class="mu" style="font-size:30px;font-weight:600">Hemsida för städfirma</span><span class="url mu" style="font-size:28px">{nr}/7</span></div>
      <div style="position:absolute;left:84px;top:300px;right:84px">
      <div class="h acc" style="font-size:150px">{nr-1}.</div>
      <div class="h" style="font-size:104px;margin-top:10px">{rubrik}</div>
      <div style="font-size:42px;line-height:1.38;margin-top:36px">{text}</div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;top:850px;padding:36px 42px">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:22px"><span class="mu" style="font-size:28px;font-weight:600">Så kan det se ut</span><span style="font:600 24px Inter;border:1px solid #d9d6ce;border-radius:999px;padding:6px 14px">Exempel</span></div>{extra}</div>
      <div class="mu" style="position:absolute;left:84px;bottom:84px;font-size:30px;font-weight:600">Svep för nästa →</div>""")
    A["kar_stad_1"] = (1080,1350, f"""<div style="position:absolute;left:84px;top:110px;right:84px">
      <div class="mu" style="font-size:34px;font-weight:600">Till dig som har en städfirma</div>
      <div class="h" style="font-size:136px;margin-top:22px">Kunden kollar <span class="acc">5 saker</span> innan hen ringer.</div>
      <div style="font-size:42px;line-height:1.38;margin-top:40px">Saknas en på din sida går samtalet ofta till nästa firma i listan.</div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;bottom:84px;padding:30px 40px;display:flex;justify-content:space-between;align-items:center;font-size:36px;font-weight:600">
      <span>Checklista i 5 bilder</span><span class="acc">Svep →</span></div>""")
    A["kar_stad_2"] = kar(2, "Pris efter RUT", "Ett prisexempel efter RUT-avdrag, eller hur ni räknar, gör att kunden vågar höra av sig i stället för att gissa.", """<div style="display:flex;justify-content:space-between;font-size:38px;font-weight:600;background:#f1efe9;border-radius:18px;padding:24px 28px"><span>Hemstäd</span><span class="acc">fr. 300 kr/h efter RUT</span></div>""")
    A["kar_stad_3"] = kar(3, "Var ni städar", "Skriv orterna och områdena ni kör till. Då slipper kunden fråga, och Google förstår var ni finns.", """<span style="display:inline-block;background:#eceae4;color:#111214;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">Gävle</span><span style="display:inline-block;background:#eceae4;color:#111214;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">Sandviken</span><span style="display:inline-block;background:#eceae4;color:#111214;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">Valbo</span><span style="display:inline-block;background:#eceae4;color:#111214;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">Skutskär</span>""")
    A["kar_stad_4"] = kar(4, "Offert med ett tryck", "En knapp för offert och ett nummer som går att trycka på direkt i mobilen. Inget letande.", """<span style="display:inline-block;background:#2b50ff;color:#fff;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">Få offert</span><span style="display:inline-block;background:#111214;color:#fff;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">Ring 026-00 00 00</span>""")
    A["kar_stad_5"] = kar(5, "Vad som ingår", "Hemstäd, flyttstäd, fönsterputs: vad gör ni, och vad ingår? En kort lista räcker.", """<span style="display:inline-block;background:#eceae4;color:#111214;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">✓ Dammtorkning</span><span style="display:inline-block;background:#eceae4;color:#111214;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">✓ Golv</span><span style="display:inline-block;background:#eceae4;color:#111214;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">✓ Kök och badrum</span>""")
    A["kar_stad_6"] = kar(6, "Trygghet", "F-skatt, försäkring och var kunden kan läsa era riktiga omdömen. Det är någon annans hem ni går in i.", """<span style="display:inline-block;background:#eceae4;color:#111214;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">✓ F-skatt</span><span style="display:inline-block;background:#eceae4;color:#111214;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">✓ Ansvarsförsäkring</span><span style="display:inline-block;background:#2b50ff;color:#fff;font:600 34px Inter;padding:14px 24px;border-radius:999px;margin:0 10px 12px 0">Läs omdömen →</span>""")
    A["kar_stad_7"] = (1080,1350, f"""<div style="position:absolute;left:84px;top:110px;right:84px">
      <div class="mu" style="font-size:34px;font-weight:600">Saknas något på din sida?</div>
      <div class="h" style="font-size:132px;margin-top:22px">Testa din hemsida <span class="acc">gratis.</span></div>
      <div style="font-size:42px;line-height:1.38;margin-top:40px">Sajtkollen visar på en minut hur sidan fungerar i mobilen.</div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;top:820px;padding:40px 46px">
      <div class="url acc" style="font-size:36px">sveblush.shop/pages/sajtkoll</div>
      <div style="font-size:32px;margin-top:20px;line-height:1.4" class="mu">Behöver du en ny sida: klar på 7 dagar, 4 900 kr exkl. moms + 249 kr/mån. Du betalar när du är nöjd.</div></div>
      <div class="mu" style="position:absolute;left:84px;bottom:84px;font-size:30px;font-weight:600">Länk i bio</div>""")
    A["pin_stad"] = (1000,1500, f"""<div style="position:absolute;left:80px;top:96px;right:80px">
      <div class="mu" style="font-size:32px;font-weight:600">Checklista för städfirmor</div>
      <div class="h" style="font-size:100px;margin-top:20px">Hemsida för städfirma: <span class="acc">5 saker kunden letar efter</span></div></div>
      <div class="card" style="position:absolute;left:80px;right:80px;top:600px;padding:44px 54px;font-size:44px;line-height:2.0">
      <div><b class="acc">1</b>&nbsp; Pris efter RUT</div><div><b class="acc">2</b>&nbsp; Orter ni städar i</div><div><b class="acc">3</b>&nbsp; Offert med ett tryck</div><div><b class="acc">4</b>&nbsp; Vad som ingår</div><div><b class="acc">5</b>&nbsp; F-skatt och försäkring</div></div>
      <div style="position:absolute;left:80px;right:80px;bottom:96px;font-size:38px;line-height:1.4"><b>Saknas något?</b> Ny sida på 7 dagar.<br><span class="acc" style="font-weight:600">4 900 kr exkl. moms · betala när du är nöjd</span></div>""")
    A["inlagg_el"] = (1080,1350, f"""<div style="position:absolute;left:84px;top:100px;right:84px">
      <div class="mu" style="font-size:34px;font-weight:600">Till dig som är elektriker</div>
      <div class="h" style="font-size:100px;margin-top:14px">Bara Facebook? <span class="acc">Kunden ser det här.</span></div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;top:440px;padding:26px 46px 30px">
      <div style="display:flex;justify-content:space-between;align-items:center"><span style="font:800 26px Inter;letter-spacing:.08em;color:#e5483b">FÖRE</span><span style="font:600 24px Inter;border:1px solid #d9d6ce;border-radius:999px;padding:6px 14px">Exempel</span></div><div style="display:flex;gap:18px;align-items:center;font-size:34px;margin-top:12px"><b style="display:inline-grid;place-items:center;width:50px;height:50px;border-radius:50%;background:#e5483b;color:#fff;font:800 30px Inter">×</b>Inga priser</div><div style="display:flex;gap:18px;align-items:center;font-size:34px;margin-top:12px"><b style="display:inline-grid;place-items:center;width:50px;height:50px;border-radius:50%;background:#e5483b;color:#fff;font:800 30px Inter">×</b>Var jobbar ni? Oklart</div><div style="display:flex;gap:18px;align-items:center;font-size:34px;margin-top:12px"><b style="display:inline-grid;place-items:center;width:50px;height:50px;border-radius:50%;background:#e5483b;color:#fff;font:800 30px Inter">×</b>Senaste inlägget från 2023</div><div style="display:flex;gap:18px;align-items:center;font-size:34px;margin-top:12px"><b style="display:inline-grid;place-items:center;width:50px;height:50px;border-radius:50%;background:#e5483b;color:#fff;font:800 30px Inter">×</b>Nummer svårt att hitta</div></div>
      <div class="card" style="position:absolute;left:84px;right:84px;top:812px;padding:26px 46px 30px">
      <span style="font:800 26px Inter;letter-spacing:.08em" class="acc">EFTER · EGEN SIDA</span><div style="display:flex;gap:18px;align-items:center;font-size:34px;margin-top:12px"><b style="display:inline-grid;place-items:center;width:50px;height:50px;border-radius:50%;background:#2b50ff;color:#fff;font:800 30px Inter">✓</b>Priser direkt</div><div style="display:flex;gap:18px;align-items:center;font-size:34px;margin-top:12px"><b style="display:inline-grid;place-items:center;width:50px;height:50px;border-radius:50%;background:#2b50ff;color:#fff;font:800 30px Inter">✓</b>Orterna ni jobbar i</div><div style="display:flex;gap:18px;align-items:center;font-size:34px;margin-top:12px"><b style="display:inline-grid;place-items:center;width:50px;height:50px;border-radius:50%;background:#2b50ff;color:#fff;font:800 30px Inter">✓</b>Ring med ett tryck</div><div style="display:flex;gap:18px;align-items:center;font-size:34px;margin-top:12px"><b style="display:inline-grid;place-items:center;width:50px;height:50px;border-radius:50%;background:#2b50ff;color:#fff;font:800 30px Inter">✓</b>Svar samma dag</div></div>
      <div style="position:absolute;left:84px;right:84px;bottom:70px;font-size:32px;line-height:1.35"><b>4 900 kr exkl. moms + 249 kr/mån.</b> Betala när du är nöjd.<br><span class="mu">Skicka till en elektriker som behöver se det här.</span></div>""")
    A["pin_el"] = (1000,1500, f"""<div style="position:absolute;left:80px;top:96px;right:80px">
      <div class="mu" style="font-size:32px;font-weight:600">Guide för elektriker och hantverkare</div>
      <div class="h" style="font-size:98px;margin-top:20px">Hemsida eller bara Facebook? <span class="acc">Det här saknar kunden</span></div></div>
      <div class="card" style="position:absolute;left:80px;right:80px;top:580px;padding:40px 54px;font-size:42px;line-height:1.9">
      <div><b class="acc">1</b>&nbsp; Priser eller prisexempel</div><div><b class="acc">2</b>&nbsp; Orterna ni jobbar i</div><div><b class="acc">3</b>&nbsp; Nummer som går att trycka på</div><div><b class="acc">4</b>&nbsp; Behörighet och F-skatt</div><div><b class="acc">5</b>&nbsp; Syns på Google, inte bara i flödet</div></div>
      <div style="position:absolute;left:80px;right:80px;bottom:96px;font-size:34px;line-height:1.4"><b>Läs guiden</b> och se vad som passar dig.<br><span class="acc" style="font-weight:600">Ny sida: 4 900 kr exkl. moms · betala när du är nöjd</span></div>""")
    return A

def render(keys):
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for k in keys:
            for n,(w,h,body) in assets(k).items():
                import os
                if os.environ.get("ONLY") and n not in os.environ["ONLY"].split(","): continue
                pg = b.new_page(viewport={"width":w,"height":h}); f=OUT/"_t.html"; f.write_text(page(T[k],w,h,body)); pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
                pg.screenshot(path=str(OUT/f"{k}_{n}.png")); pg.close()
        b.close()

if __name__ == "__main__":
    render(sys.argv[1:] or list(T))
