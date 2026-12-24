#!/usr/bin/env python3
"""Bygger en förhandsvisning och tre säljmejl från _foretag/<slug>/data.json.

Användning:  python3 _verktyg/bygg.py <slug>
Skriver:     <slug>/index.html  (publiceras på GitHub Pages)
             _foretag/<slug>/mejl1.txt, mejl2.txt, mejl3.txt  (publiceras inte – mappar som börjar med _ ignoreras av Pages)
"""
import json, sys, pathlib, re, datetime
from teman import TEMAN, illustration

ROT = pathlib.Path(__file__).resolve().parent.parent
BAS_URL = "https://forslag.sveblush.shop"
# Länken i mejlen skrivs UTAN https:// (24 dec): Gmail-connectorn gör om varje https://-länk till en
# osignerad google.com/url-omdirigering som visar "Redirect Notice" och troligen ger skräppost.
# Mottagarens mejlprogram gör själv om forslag.sveblush.shop/... till en klickbar länk.
MEJL_URL = "forslag.sveblush.shop"
KRAV = ["slug", "namn", "bolag", "bolagsform", "logo", "tema", "adress", "postnr", "stad", "telefon", "telefonIntl",
        "betyg", "oppettider", "tjanster", "varfor", "faq", "text", "pitch", "seo", "schemaTyp", "mejl"]
TEXTKRAV = ["rubrik", "ingress", "tjanstRubrik", "prisNot", "varforKicker", "varforRubrik", "kontaktRubrik", "kontaktText",
            "pitchRubrik", "pitchIngress", "enhet", "enhetPlural", "pratText"]
# Fält som aldrig får hamna i den publika sidan (mottagare, källor, interna anteckningar, id-nummer)
PRIVAT = {"befintligSajt", "typ", "mejl", "besok", "kallor", "status", "orgnr", "personnr", "kanal", "epost", "notering", "ab", "domankoll", "kopsignal", "signaler"}
IDNUMMER = re.compile(r"\b(?:\d{2})?\d{6}[-+]?\d{4}\b")
MEJLKRAV = ["till", "amne", "hej", "iakttagelse", "problem", "fordelar", "prisJamforelse", "psDatum", "kontaktVal"]


def fel(m):
    sys.exit(f"STOPP: {m}")


def kr(n):
    return f"{n:,}".replace(",", " ") + " kr"


def kontrollera(d):
    besok = d.get("kanal") == "besok"
    # Lärdom 4 dec: logotypen klipps med "…" i mobilmenyn när den är lång (kontroll.py fångar inte det).
    # "Bilverkstan Johan Eriksson" (26) och "Hultmans Gummiverkstad" (22) klipptes, "Granströms Bilservice" (21) gick.
    logo_len = len(" ".join(d.get("logo") or []))
    if logo_len > 21:
        print(f"VARNING: logotypen \"{' '.join(d['logo'])}\" har {logo_len} tecken – klipps troligen i mobilmenyn. "
              "Korta andra delen (t.ex. \"Gummiverkstad\" → \"Gummi\") och titta på mobil.png.")
    for k in KRAV:
        if besok and k == "mejl":
            continue
        if d.get("utanTelefon") and k in ("telefon", "telefonIntl", "betyg"):
            continue
        if k not in d or d[k] in (None, "", [], {}):
            fel(f"fält saknas: {k}")
    for k in TEXTKRAV:
        if not d["text"].get(k):
            fel(f"text.{k} saknas")
    for k in ([] if besok else MEJLKRAV):
        if not d["mejl"].get(k):
            fel(f"mejl.{k} saknas")
    if besok:
        for k in ("hej", "iakttagelse", "problem", "fordelar", "prisJamforelse", "psDatum"):
            if not d.get("besok", {}).get(k):
                fel(f"besok.{k} saknas")
        if d.get("mejl"):
            fel("kanal besok får inte ha mejl – enskild firma mejlas aldrig")
    elif d["bolagsform"] not in ("AB", "HB", "KB"):
        fel("bolagsform måste vara AB, HB eller KB – enskild firma mejlas inte (använd kanal: besok)")
    if d["tema"] not in TEMAN:
        fel(f"okänt tema {d['tema']} – välj bland {list(TEMAN)}")
    if len(d["oppettider"]) != 7:
        fel("oppettider måste ha 7 rader (måndag–söndag)")
    if len(d["varfor"]) != 3 or len(d["pitch"]["idag"]) != 4 or len(d["pitch"]["medSida"]) != 4:
        fel("varfor ska ha 3 kort, pitch.idag och pitch.medSida 4 punkter var")
    for x in (d.get("mejl") or {}).get("svagheter") or []:
        if not all(str(x.get(k, "")).strip() for k in ("brist", "forbattring", "kalla")):
            fel("mejl.svagheter: varje punkt behöver brist, forbattring och kalla")
    if len((d.get("mejl") or {}).get("svagheter") or []) > 2:
        fel("mejl.svagheter: högst 2 punkter")
    # Stark brist för Lyft (Elliots ja 17 dec 16:20) – samma regel som sista_kontroll.py
    _fore = ROT / "_verktyg" / "personlig_fore_18dec.txt"
    _undantag = {r.strip() for r in _fore.read_text().splitlines() if r.strip() and not r.startswith("#")} if _fore.exists() else set()
    _sv = (d.get("mejl") or {}).get("svagheter") or []
    if d.get("typ") == "lyft" and not d.get("prisVersion") and d.get("slug") not in _undantag and not besok:
        if not _sv or str(_sv[0].get("styrka", "")).strip().lower() != "stark":
            fel("Lyft kräver en stark brist först: mejl.svagheter[0].styrka = \"stark\" (stavfel eller en saknad rad räcker inte) – se kallor-och-svagheter.md")
    if len((d.get("besok") if besok else d["mejl"])["fordelar"]) != 4:
        fel("mejl.fordelar ska ha 4 punkter")
    # 16 dec: 4 av 10 sidor underkändes av kontroll.py ("mottagarens adress läcker") för att e-postadressen
    # stod i en FAQ-rad. Fånga det redan här, före den långsamma kontrollen.
    till = ((d.get("mejl") or {}).get("till") or "").strip().lower()
    if till and till in json.dumps({k: v for k, v in d.items() if k not in PRIVAT}, ensure_ascii=False).lower():
        fel(f"mottagarens adress {till} står i publik text (faq/text) – skriv 'skicka ett mejl' i stället")
    if d.get("stil"):
        stil_kontroll(d["stil"])
    if d.get("personlig"):
        personlig_kontroll(d)
    if d.get("egenSida"):
        print(f"HOPPAR ÖVER {d['slug']}: egen specialbyggd sida (egenSida) – byggs inte om med mallen")
        sys.exit(0)
    if d.get("utanTelefon"):
        pass  # Elliots order 4 dec: sida utan telefonnummer (t.ex. MDcards) – knapparna blir "Hitta hit"
    elif not re.fullmatch(r"\+46\d{7,10}", d["telefonIntl"] or ""):
        fel("telefonIntl ska vara +46…")
    blob = json.dumps(d, ensure_ascii=False)
    if "orgnr" in d or "personnr" in d or IDNUMMER.search(re.sub(r"\+46\d+", "", blob)):
        fel("organisations-/personnummer får aldrig skrivas i data.json – ta bort det")
    if d.get("mejl", {}).get("test") not in (None, "lank-2", "pris-1", "pris-2"):
        fel("mejl.test ska vara \"pris-2\" (nya priser från 17 dec), \"pris-1\", \"lank-2\" (gamla leads) eller saknas")
    if d.get("mejl", {}).get("variant") not in (None, "A", "B"):
        fel("mejl.variant ska vara A eller B")
    # 14 dec: hakparentes-kollen är skiftlägeskänslig ([SAKNAS], [NAMN]) så att citerad länktext i kallor
    # (t.ex. [Om oss](…)) inte stoppar bygget i onödan. XXX/TODO/lorem fångas som förut oavsett skiftläge.
    if re.search(r"\[[A-ZÅÄÖ ]+\]", blob) or re.search(r"XXX|TODO|lorem", blob, re.I):
        fel("platshållare kvar i data.json")
    # Domänkoll (26 nov, efter tre missar: MD Bilreparationer, Jockes Bilservice, Sun Nails hade egna sidor).
    # Krav för nya mejl-leads: domankoll = {"namnDoman": "<namn>.se", "status": "ledig" | "parkerad", "bevis": "..."}.
    # "ledig" = Shopify-kollen säger ledig. "parkerad" = domänen öppnad och visar bara registrarens parkeringssida.
    # Upptagen domän som inte kunnat öppnas och visats parkerad = HOPPA ÖVER företaget.
    # Lyft (Elliots ja 1 dec): företaget HAR en hemsida men den är dålig. Ingen domänkoll –
    # i stället befintligSajt = {url, poang, brister: [kod…], kontrollerad: datum} från sajtkoll.py.
    if d.get("typ") == "lyft":
        bs = d.get("befintligSajt") or {}
        if not bs.get("url") or not bs.get("kontrollerad") or len(bs.get("brister") or []) < 2 or (bs.get("poang") or 0) < 3:
            fel("typ lyft kräver befintligSajt {url, poang ≥ 3, brister (minst 2 koder från sajtkoll.py), kontrollerad}")
    elif d.get("kanal") != "besok" and not (ROT / "_foretag" / d["slug"] / "mejl1.txt").exists():
        dk = d.get("domankoll") or {}
        if not dk.get("namnDoman") or dk.get("status") not in ("ledig", "parkerad") or not dk.get("bevis"):
            fel("domankoll saknas eller är inte godkänd – öppna <namn>.se (och varianter med ort) och skriv "
                "domankoll {namnDoman, status: ledig|parkerad, bevis}. Har företaget en egen sida: hoppa över det.")
    # Leadjakt 26 nov: inga webbadresser i mejltexten (Gmail gör dem till länkar → fler länkar, sämre leverans)
    mj = d.get("mejl", {})
    doman = re.compile(r"\b[\w-]+\.(?:se|com|nu|net|org|io)\b", re.I)
    for k in ("hej", "iakttagelse", "problem"):
        if doman.search(str(mj.get(k, ""))):
            msg = f"mejl.{k} innehåller en webbadress ({doman.search(str(mj[k])).group(0)}) – skriv t.ex. 'på Kundernas sida' i stället"
            if (ROT / "_foretag" / d["slug"] / "mejl1.txt").exists():
                print("VARNING (redan byggt/skickat):", msg)
            else:
                fel(msg)



# Design DNA (Elliots ja 12 dec): kundens EGNA färger och typsnitt, mätta från deras offentliga sajt med
# _verktyg/stil_fran_sajt.py. Bara färg och typsnitt – aldrig deras logga eller bilder utan lov.
# data.json: "stil": {"acc": "#1f5f8b", "acc_d": "#9fd0f0" (valfri), "font": "Montserrat" (valfri, Google Fonts),
#                     "w": "700" (valfri), "kalla": "https://kund.se (mätt 2026-12-12)"}
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")


def _lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def kontrast(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def ljusare(h, andel=0.55):
    """Ljus nyans av samma kulör för mörkt läge – behåller färgmättnaden så att den inte blir grå."""
    import colorsys
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    hh, l, s = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb(hh, max(l, 0.74), max(s, 0.55) if s > 0.12 else s)
    return "#" + "".join(f"{round(x * 255):02x}" for x in (r, g, b))


def stil_kontroll(st):
    if not str(st.get("kalla", "")).strip():
        fel("stil.kalla saknas – ange sajten färgerna mättes från och datum")
    if not HEX.match(str(st.get("acc", ""))):
        fel("stil.acc måste vara #rrggbb")
    if kontrast(st["acc"], "#ffffff") < 4.5:
        fel(f"stil.acc {st['acc']} har för låg kontrast mot vit knapptext ({kontrast(st['acc'], '#ffffff'):.1f} < 4.5) – välj en mörkare nyans av deras färg")
    acc_d = st.get("acc_d") or ljusare(st["acc"])
    if not HEX.match(acc_d) or kontrast(acc_d, "#141216") < 4.5:
        fel(f"stil.acc_d {acc_d} har för låg kontrast i mörkt läge – ange en ljusare nyans")
    if st.get("font") and not re.match(r"^[A-Za-z][A-Za-z ]{1,40}$", st["font"]):
        fel("stil.font ska vara ett Google Fonts-namn, t.ex. Montserrat")
    if st.get("w") and str(st["w"]) not in ("400", "500", "600", "700", "800"):
        fel("stil.w ska vara 400–800")


def stil_tema(t, st):
    if not st:
        return t
    t = dict(t)
    t["acc"] = st["acc"]
    t["acc_d"] = st.get("acc_d") or ljusare(st["acc"])
    if st.get("font"):
        w = str(st.get("w") or "600")
        t["font"] = st["font"].replace(" ", "+") + ":wght@" + w
        t["font_css"] = f'"{st["font"]}",system-ui,sans-serif'
        t["w"] = w
    return t

# ---- Signatur Personlig 3.0 (Elliots order 17 dec): varje företag får en egen, handbyggd sida -------------------
# Nattkörningen skriver _foretag/<slug>/sida.html (egen design, eget typsnittspar, egna färger, kundens röst) och
# data.json "personlig": {"koncept": "...", "rubrikfont": "...", "brodfont": "...", "acc": "#hex", "bg": "#hex",
# "hero": "...", "jamfordMed": "<slug>"}. bygg.py lägger på säljkitet (_mall/saljkit.html: banner, säljpanel,
# ja-vägar, panel_oppnad/ja_klick), noindex, JSON-LD och besöksräknaren, och skriver <slug>/index.html.
PERS_KRAV = ["koncept", "rubrikfont", "brodfont", "acc", "bg", "hero"]


# Slags drag som redan blivit mönster (drag.md, veckoanalys v.51). Samma familj som en av de 8 senaste = stopp.
DRAG_FAMILJER = {
    "hårslingor/färgprov": ["hårslinga", "hårslingor", "slingor", "färgprov", "provkarta"],
    "lånad ram": ["anslag", "tavla", "anteckningsblock", "blåritning", "ritning", "spegel", "elskåp", "säkring"],
    "betyget som bild": ["betyg som", "betyget", "betygen", "omdömen som"],
    "tjänstelistan som objekt": ["tjänsterna som", "behandlingstiden som", "register", "staplar"],
}


def personlig_kontroll(d):
    pe = d.get("personlig")
    if not isinstance(pe, dict):
        fel("personlig ska vara ett objekt med " + ", ".join(PERS_KRAV))
    for k in PERS_KRAV:
        if not str(pe.get(k, "")).strip():
            fel(f"personlig.{k} saknas")
    if len(pe["koncept"].split()) < 4:
        fel("personlig.koncept: skriv konceptet i en hel mening (t.ex. 'surdegsbageri i gamla stan: mjöl, linne och handskrift')")
    for k in ("acc", "bg"):
        if not HEX.match(pe[k]):
            fel(f"personlig.{k} ska vara #rrggbb")
    src = ROT / "_foretag" / d["slug"] / "sida.html"
    if not src.exists():
        fel(f"personlig sida kräver _foretag/{d['slug']}/sida.html")
    # Aldrig kopior: samma rubriktypsnitt + samma accentfärg som en annan personlig sida i samma bransch = stopp.
    # Samma rubriktypsnitt som någon av de 6 senaste personliga sidorna (alla branscher) = stopp.
    andra = []
    for f in (ROT / "_foretag").glob("*/data.json"):
        if f.parent.name == d["slug"]:
            continue
        try:
            o = json.loads(f.read_text())
        except Exception:
            continue
        if isinstance(o.get("personlig"), dict):
            andra.append((f.stat().st_mtime, f.parent.name, o.get("tema"), o["personlig"]))
    andra.sort(reverse=True)
    rf = pe["rubrikfont"].strip().lower()
    for _, slug, tema, op in andra:
        if tema == d["tema"] and str(op.get("rubrikfont", "")).strip().lower() == rf and str(op.get("acc", "")).lower() == pe["acc"].lower():
            fel(f"för likt {slug}: samma rubriktypsnitt och accentfärg i samma bransch – välj ett eget uttryck")
        if str(op.get("hero", "")).strip().lower() == pe["hero"].strip().lower() and tema == d["tema"]:
            fel(f"för likt {slug}: samma hero-uppbyggnad ({pe['hero']}) i samma bransch")
    if rf in [str(op.get("rubrikfont", "")).strip().lower() for _, _, _, op in andra[:6]]:
        fel(f"rubriktypsnittet {pe['rubrikfont']} används redan av en av de 6 senaste personliga sidorna – välj ett annat")
    # Designsmak (Elliots order 17 dec, skillen hemsidebyra-designsmak): nya sidor måste namnge sitt huvuddrag,
    # får inte återanvända ett av de 6 senaste dragen, och ljus/gräddvit grund spärras när den blivit ett eget default.
    fore = ROT / "_verktyg" / "personlig_fore_18dec.txt"
    gamla = {r.strip() for r in fore.read_text().splitlines() if r.strip() and not r.startswith("#")} if fore.exists() else set()
    if d["slug"] not in gamla:
        drag = str(pe.get("drag", "")).strip()
        if len(drag.split()) < 3:
            fel("personlig.drag saknas: skriv sidans huvuddrag i några ord (t.ex. 'tegelvägg som grund, prislista som stämplar'), se skillen hemsidebyra-designsmak")
        senaste = andra[:6]
        norm = lambda t: " ".join(re.findall(r"[a-zåäö0-9]+", str(t).lower()))
        if norm(drag) in [norm(op.get("drag", "")) for _, _, _, op in senaste if op.get("drag")]:
            fel("personlig.drag är samma som en av de 6 senaste sidorna – välj ett annat slags drag")
        def ljus(h):
            try:
                r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
            except Exception:
                return False
            return 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.8
        if ljus(pe["bg"]) and sum(ljus(str(op.get("bg", ""))) for _, _, _, op in senaste) >= 4:
            fel(f"ljus grund ({pe['bg']}) igen: minst 4 av de 6 senaste personliga sidorna har ljus/gräddvit grund. Ta grunden från ämnet (deras kväll, vägg, material, skylt) – se hemsidebyra-designsmak")
        # Veckoanalys v.51 (20 dec): spärrarna ovan släppte igenom förväxlingsbara sidor (samma slags drag med andra ord,
        # och samma grundton i samma bransch). Gäller bara sidor som inte är publicerade än, så ombyggnad av skickade
        # förslag (säljkitet) bygger byte för byte som förut.
        if not (ROT / d["slug"] / "index.html").exists():
            for familj, ord_ in DRAG_FAMILJER.items():
                if any(o in norm(drag) for o in ord_):
                    for _, slug2, _, op in andra[:8]:
                        if any(o in norm(op.get("drag", "")) for o in ord_):
                            fel(f"personlig.drag är samma slags drag som {slug2} ({familj}) – ta draget från något annat (plats, material, tid, arbetsmoment), se _mall/personlig/drag.md")
            def hsl(h):
                import colorsys
                try:
                    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
                except Exception:
                    return None
                hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
                return hh * 360, ll, ss
            egen = hsl(pe["bg"])
            for _, slug2, tema2, op in andra[:8]:
                ann = hsl(str(op.get("bg", "")))
                if not egen or not ann or tema2 != d["tema"]:
                    continue
                dh = min(abs(egen[0] - ann[0]), 360 - abs(egen[0] - ann[0]))
                gra = egen[2] < 0.12 and ann[2] < 0.12
                if abs(egen[1] - ann[1]) < 0.12 and (gra or dh < 25):
                    fel(f"grunden {pe['bg']} är för lik {slug2} ({op.get('bg')}) i samma bransch – sidorna blir förväxlingsbara i mobilen. Välj en annan ton eller ljushet")


def bygg_personlig(d, s):
    html = (ROT / "_foretag" / d["slug"] / "sida.html").read_text()
    if "{{" in html:
        fel("mallfält kvar i sida.html")
    if not re.search(r"<h1[\s>]", html):
        fel("sida.html saknar <h1>")
    if not d.get("utanTelefon") and 'href="tel:' not in html:
        fel("sida.html saknar klickbar telefonlänk (tel:)")
    if re.search(r"https?://(?!fonts\.(?:googleapis|gstatic)\.com|www\.google\.com/maps|maps\.google)[^\"')\s]+\.(?:jpe?g|png|webp|gif|avif)", html, re.I):
        fel("sida.html länkar bilder från andra sajter – bara egna filer i <slug>/bilder/ (och bara bilder vi har rätt att använda)")
    kit = (ROT / "_mall" / "saljkit.html").read_text()
    css, rest = kit.split("<!--SBK-TOP-->")
    top, bottom = rest.split("<!--SBK-BOTTOM-->")
    css = css.replace("<!--SBK-CSS-->", "").strip()
    pe = d["personlig"]
    acc = pe.get("knapp", pe["acc"])
    ink = "#ffffff" if kontrast(acc, "#ffffff") >= 4.5 else "#141216"
    if max(kontrast(acc, "#ffffff"), kontrast(acc, "#141216")) < 4.5:
        fel("personlig.knapp/acc ger för låg kontrast för knapptext – ange personlig.knapp")
    acc_text = acc if kontrast(acc, "#faf9f7") >= 4.5 else "#17161a"
    css = css.replace("<style>", f"<style>:root{{--sbk-acc:{acc};--sbk-ink:{ink};--sbk-accText:{acc_text}}}", 1)
    bottom = bottom.replace("{{SBK_DATA}}", json.dumps({"namn": d["namn"], "text": d["text"], "pitch": d["pitch"]}, ensure_ascii=False).replace("</", "<\\/"))
    bottom = bottom.replace("{{SBK_SALJARE}}", json.dumps(s, ensure_ascii=False))
    adr = {"@type": "PostalAddress", "streetAddress": d["adress"], "postalCode": d["postnr"], "addressLocality": d["stad"], "addressCountry": "SE"}
    schema = {"@context": "https://schema.org", "@type": d["schemaTyp"], "name": d["namn"], "address": adr,
              **({"telephone": d["telefonIntl"]} if d.get("telefonIntl") else {})}
    same = [u for u in (d.get("instagram"), d.get("facebook"), d.get("bokning")) if u]
    if same:
        schema["sameAs"] = same
    head = ('<meta name="robots" content="noindex,nofollow">'
            f'<meta name="description" content="{d["seo"]["description"].replace(chr(34), "&quot;")}">'
            f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>\n' + css)
    if "</head>" not in html or not re.search(r"<body[^>]*>", html):
        fel("sida.html behöver <head> och <body>")
    html = re.sub(r'<meta name="robots"[^>]*>', "", html)
    html = html.replace("</head>", head + "\n</head>", 1)
    html = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + "\n" + top.strip(), html, count=1)
    html = html.replace("</body>", bottom.strip() + "\n</body>", 1)
    if not re.search(r"<title>[^<]+</title>", html):
        html = html.replace("</head>", f"<title>{d['seo']['title']}</title>\n</head>", 1)
    return html



def bygg_sida(d, s):
    t = stil_tema(TEMAN[d["tema"]], d.get("stil"))
    adr = f'{d["adress"]}, {d["postnr"]} {d["stad"]}'
    schema = {"@context": "https://schema.org", "@type": d["schemaTyp"], "name": d["namn"], **({"telephone": d["telefonIntl"]} if d.get("telefonIntl") else {}),
              "address": {"@type": "PostalAddress", "streetAddress": d["adress"], "postalCode": d["postnr"],
                          "addressLocality": d["stad"], "addressCountry": "SE"}}
    if d.get("lat"):
        schema["geo"] = {"@type": "GeoCoordinates", "latitude": d["lat"], "longitude": d["lng"]}
    same = [u for u in (d.get("instagram"), d.get("facebook"), d.get("bokning")) if u]
    if same:
        schema["sameAs"] = same
    if d.get("personlig"):
        html = bygg_personlig(d, s)
        rep = {}
    else:
        html = (ROT / "_mall" / "template.html").read_text()
    rep = rep if d.get("personlig") else {"{{SEO_TITLE}}": d["seo"]["title"], "{{SEO_DESC}}": d["seo"]["description"], "{{ACCENT}}": t["acc"],
           "{{ACCENT_D}}": t["acc_d"], "{{CLAY}}": t["clay"], "{{CLAY_D}}": t["clay_d"], "{{CLAY2}}": t["clay2"],
           "{{FONT_URL}}": t["font"], "{{FONT_CSS}}": t["font_css"], "{{FONT_W}}": t["w"],
           "{{TEMA}}": d["tema"], "{{SCHEMA}}": json.dumps(schema, ensure_ascii=False), "{{ILLUSTRATION}}": illustration(d["tema"]),
           "{{DATA}}": json.dumps({k: v for k, v in d.items() if k not in PRIVAT}, ensure_ascii=False).replace("</", "<\\/"),
           "{{SALJARE}}": json.dumps(s, ensure_ascii=False)}
    for k, v in rep.items():
        html = html.replace(k, v.replace('"', "&quot;") if k in ("{{SEO_TITLE}}", "{{SEO_DESC}}") else v)
    nav = d["text"].get("navTjanster")
    if nav and not d.get("personlig"):
        html = html.replace("Tjänster &amp; priser", nav.replace("&", "&amp;"))
    if "{{" in html and not d.get("personlig"):
        fel("mallfält kvar: " + re.search(r"\{\{\w+\}\}", html).group())
    # Besöksräknare (Elliots ja 26 nov): ett anonymt "forslag_visning" till PostHog när sidan öppnas på
    # forslag.sveblush.shop. Inga cookies, ingen lagring i webbläsaren, ingen person (IP anonymiseras i projektet).
    # Ringlistan ringer de som tittat först. Aldrig spårning i själva mejlen.
    # v.48: egna kontroller med ?test=… eller ?intern=1 i adressen räknas inte (Wahras 26 nov var ?test=claude).
    if s.get("posthog"):
        # 12 dec (Elliots ja): samma anonyma id per sidvisning används även för panel_oppnad och ja_klick
        # (mallen anropar window.sbEv), så tratten öppnad → panel → ja-klick kan mätas. Fortfarande inga cookies.
        rakna = ("<script>try{if(location.hostname==='forslag.sveblush.shop'&&!/[?&](test|intern)=/.test(location.search)&&navigator.sendBeacon){"
                 "var sbId='anon-'+Math.random().toString(36).slice(2);window.sbEv=function(e,p){var q={slug:'" + d["slug"] + "',"
                 "mobil:innerWidth<700,$current_url:location.href,$process_person_profile:false};for(var k in (p||{}))q[k]=p[k];"
                 "navigator.sendBeacon('https://eu.i.posthog.com/i/v0/e/',JSON.stringify({api_key:'" + s["posthog"] + "',event:e,distinct_id:sbId,properties:q}))};"
                 "window.sbEv('forslag_visning',{las_saljpanel:location.hash==='#forslag'})}}catch(e){}</script>")
        html = html.replace("</body>", rakna + "\n</body>", 1)
    out = ROT / d["slug"] / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html)
    return out


def svag_block(m):
    """Svagheter (Elliots order 3 dec): 1–2 verifierade brister, var och en med vad vår sida gör bättre.
    Ärligt och sakligt – samma punkter hamnar i ringlistan. Saknas de används m["problem"]."""
    sv = m.get("svagheter") or []
    if not sv:
        return m["problem"]
    rader = "\n".join(f'• {x["brist"].rstrip(".")}. {x["forbattring"].rstrip(".")}.' for x in sv[:2])
    return f"Ärligt talat, två saker kostar er kunder i dag:\n{rader}" if len(sv) > 1 else f"Ärligt talat, en sak kostar er kunder i dag:\n{rader}"


def bygg_mejl(d, s):
    m, lank = d["mejl"], f'{MEJL_URL}/{d["slug"]}/#forslag'
    ford = "\n".join(f"• {a}. {b}" for a, b in m["fordelar"])
    sig = f'Varma hälsningar\n{s["namn"]}\n{s["foretag"]} · {s.get("webb", "")}\n{s["tel"]} · {s["mejl"]}'.replace(" · \n", "\n")
    # Förstamejl v2 (24 nov, efter forskning: Gong/Woodpecker/Instantly – under ca 125 ord, ett enda
    # intresse-CTA, max två länkar, källa till adressen enligt GDPR art. 14). Samma text för A och B;
    # från 25 nov testar variant A/B ämnesraden (sätts i data.json av Del A).
    svag = svag_block(m)
    kalla = f' Er adress hittade jag på {m["adressKalla"]}.' if m.get("adressKalla") else ""
    m1 = f'''Hej {m["hej"]},

Jag heter {s["namn"]} och bygger hemsidor åt lokala företag. {m["iakttagelse"]}

{svag}

{"Så jag har byggt en hemsida åt er som löser det. Den är redan klar:" if m.get("svagheter") else "Så jag har byggt en hemsida åt er. Den är redan klar:"}
{lank}

Vill ni ha den är den live på er egen adress inom 7 dagar. {kr(s["engang"])} en gång och {kr(s["manad"])} i månaden, exkl. moms – och ni betalar först när ni är nöjda.

Ska jag göra klart den åt er? Ett "ja" räcker.

{sig}

P.S. Sidan ligger uppe till {m["psDatum"]}.{kalla} Vill ni inte få fler mejl från mig räcker det att svara "nej tack".
'''
    pris1_b = m.get("variant") == "B" and m.get("test") in ("pris-1", "pris-2")
    if pris1_b:
        # A/B-test 3 "pris-1" (Elliots ja 12 dec 00:09): länk kvar, INGET pris och en intressefråga i
        # stället för köpfrågan (Gong 304k mejl: intresse-CTA bäst; mockup-först: inget pris i mejl 1).
        m1 = f'''Hej {m["hej"]},

Jag heter {s["namn"]} och bygger hemsidor åt lokala företag. {m["iakttagelse"]}

{svag}

{"Så jag har byggt en hemsida åt er som löser det. Den är redan klar:" if m.get("svagheter") else "Så jag har byggt en hemsida åt er. Den är redan klar:"}
{lank}

Är det något för er? Ett kort ja eller nej räcker, så hör jag av mig därefter.

{sig}

P.S. Sidan ligger uppe till {m["psDatum"]}.{kalla} Vill ni inte få fler mejl från mig räcker det att svara "nej tack".
'''
    if m.get("variant") == "B" and m.get("test") == "lank-2":
        # A/B-test 2 (från 25 nov, Elliots ja 24 nov): förstamejl UTAN länk – intresse-CTA, länken
        # skickas automatiskt (mejl_lank.txt) av inkorgsuppgiften när de svarar.
        m1 = f'''Hej {m["hej"]},

Jag heter {s["namn"]} och bygger hemsidor åt lokala företag. {m["iakttagelse"]}

{svag}

{"Så jag har byggt en hemsida åt er som löser det. Den är redan klar." if m.get("svagheter") else "Så jag har byggt en hemsida åt er, med era tjänster, öppettider och omdömen. Den är redan klar."}

Vill ni ha den är den live på er egen adress inom 7 dagar. {kr(s["engang"])} en gång och {kr(s["manad"])} i månaden, exkl. moms – och ni betalar först när ni är nöjda.

Vill ni se den? Svara bara "ja", så skickar jag länken.

{sig}

P.S. Sidan ligger uppe till {m["psDatum"]}.{kalla} Vill ni inte få fler mejl från mig räcker det att svara "nej tack".
'''
    if d.get("typ") == "lyft":
        # Lyft (1 dec): samma upplägg, men de HAR en sida. Problem = högst två brister från sajtkoll.py.
        # Ämnesraden är densamma (räknas av utskick/leadjakt via "jag har byggt en hemsida åt er").
        bygg_rad = "Så jag har byggt en ny version av er sida som löser det." if m.get("svagheter") else "Så jag har byggt en ny version av er sida, gjord för mobilen."
        live_rad = (f"Vill ni ha den byter jag ut den gamla inom 7 dagar, och ni behåller adressen och e-posten. "
                    f"{kr(s['engang'])} en gång och {kr(s['manad'])} i månaden, exkl. moms – och ni betalar först när ni är nöjda.")
        if pris1_b:
            mitt = f'{bygg_rad} Den är redan klar:\n{lank}\n\nNi behåller adressen och e-posten. Är det något för er? Ett kort ja eller nej räcker.'
        elif m.get("variant") == "B" and m.get("test") == "lank-2":
            mitt = f'{bygg_rad} Den är redan klar.\n\n{live_rad}\n\nVill ni se den bredvid er nuvarande? Svara bara "ja", så skickar jag länken.'
        else:
            mitt = f'{bygg_rad} Den är redan klar:\n{lank}\n\n{live_rad}\n\nSka jag göra klart den åt er? Ett "ja" räcker.'
        m1 = f'''Hej {m["hej"]},

Jag heter {s["namn"]} och bygger hemsidor åt lokala företag. {m["iakttagelse"]}

{svag}

{mitt}

{sig}

P.S. Förslaget ligger uppe till {m["psDatum"]}.{kalla} Vill ni inte få fler mejl från mig räcker det att svara "nej tack".
'''
    # Leverans (12 dec, forskning: en enda länk i ett kallt förstamejl ger bäst inkorgsplacering; Gmail gör
    # signaturens bara domän till en andra länk). Förstamejlet får därför signaturen utan webbadress.
    if s.get("webb"):
        m1 = m1.replace(f' · {s["webb"]}', '')
    if m.get("test") in ("pris-1", "pris-2"):
        # Kundens perspektiv (Elliots ja 12 dec 01:02): (2) börja med dem, inte med "Jag heter …",
        # (4) ta bort deras arbete, (5) gör ett ja ofarligt (bara variant B – A är kontrollen i pristestet).
        oppning = ("Jag har tittat på er hemsida i mobilen. " if d.get("typ") == "lyft"
                   else "Jag har tittat på hur ni syns på nätet. ")
        m1 = m1.replace(f'Jag heter {s["namn"]} och bygger hemsidor åt lokala företag. ', oppning, 1)
        m1 = m1.replace(f'{lank}\n\n', f'{lank}\n\nNi behöver inte göra något själva, jag sköter allt.\n\n', 1)
        trygg = 'Vill du att jag ringer och visar den på fem minuter? Det kostar inget att titta, ett kort ja räcker.'
        m1 = m1.replace('Är det något för er? Ett kort ja eller nej räcker, så hör jag av mig därefter.', trygg)
        m1 = m1.replace('Ärligt talat, två saker', 'Två saker', 1).replace('Ärligt talat, en sak', 'En sak', 1)
        m1 = m1.replace('Ni behåller adressen och e-posten. Är det något för er? Ett kort ja eller nej räcker.', 'Ni behåller adressen och e-posten. ' + trygg)
        if m.get("variant") == "B":  # A är redan nära ordgränsen med prisraden
            m1 = m1.replace(f'\n{s["namn"]}\n{s["foretag"]}\n', f'\n{s["namn"]}\n{s["foretag"]} · hemsidor åt lokala företag\n', 1)
    mlank = f'''Hej {m["hej"]},

Tack! Här är sidan jag har byggt åt {d["namn"]}:
{lank}

Titta gärna på mobilen – det är där de flesta av era kunder kommer att se den. Säg till om något ska ändras, eller svara "ja" om ni vill att jag gör klart den. {kr(s["engang"])} en gång och {kr(s["manad"])} i månaden, exkl. moms – ni betalar först när ni är nöjda.

{sig}
'''
    m2 = f'''Hej igen {m["hej"]},

Sidan jag byggt åt er ligger kvar här: {lank}

Två sätt att gå vidare:
1. Svara "ja, testa" – så lägger jag in era egna bilder, utan kostnad, innan ni bestämmer er.
2. Svara med en tid – så ringer jag er eller {m["kontaktVal"]} i tio minuter.

Ni behöver inte göra något själva – texter, bilder, domän och Google-uppgifter sköter jag. Passar det inte räcker det att svara "nej tack".

Varma hälsningar
{s["namn"]} · {s["tel"]}
'''
    if m.get("nyttVarde"):
        # Mejlprompt 10 (Elliots ja 12 dec): påminnelse 1 med EN ny verifierad sak som inte stod i
        # förstamejlet, högst ca 50 ord, ingen skuld, en ja/nej-fråga. Del A skriver mejl.nyttVarde.
        m2 = f'''Hej igen {m["hej"]},

{m["nyttVarde"].strip()}

Förslaget ligger kvar här: {lank}

Är det värt en titt? Ett kort ja eller nej räcker.

Varma hälsningar
{s["namn"]} · {s["tel"]}
'''
        if len(m["nyttVarde"].split()) > 30:
            fel("mejl.nyttVarde ska vara högst 30 ord (mejlprompt 10: påminnelsen högst ca 50 ord)")
    m3 = f'''Hej {m["hej"]},

Det här är mitt sista mejl om sidan. Förhandsvisningen tas ned den {m["psDatum"]}.

Vill ni ha den räcker ett "ja", så är den live på er egen adress inom en vecka. Vill ni prata först är ni alltid välkomna att ringa mig på {s["tel"]} – även längre fram.

Oavsett vad ni väljer: lycka till.

{sig}
'''
    ut = ROT / "_foretag" / d["slug"]
    amne = m["amne"]
    (ut / "mejl1.txt").write_text(f"Till: {m['till']}\nÄmne: {amne}\n\n{m1}")
    (ut / "mejl2.txt").write_text(f"Till: {m['till']}\nÄmne: Sv: {amne}\n\n{m2}")
    (ut / "mejl3.txt").write_text(f"Till: {m['till']}\nÄmne: Sv: {amne}\n\n{m3}")
    (ut / "mejl_lank.txt").write_text(f"Till: {m['till']}\nÄmne: Sv: {amne}\n\n{mlank}")
    ord_ = len(m1.split())
    lo, hi = 70, 175
    if not lo <= ord_ <= hi:
        fel(f"mejl 1 har {ord_} ord – ska vara {lo}–{hi} (sikta på ca 110–130; korta iakttagelse/problem)")
    if re.search(r"\[|\]|XXX", m1):
        fel("platshållare kvar i mejl 1")
    if d["namn"].split()[0] not in m1:
        fel("företagsnamnet syns inte i mejlet")
    return ord_


def bygg_besok(d, s):
    """Ring-/besöksmanus för enskild firma (marknadsföringslagen: inga mejl utan samtycke)."""
    b, lank = d["besok"], f'{BAS_URL}/{d["slug"]}/#forslag'
    ford = "\n".join(f"  • {a} – {c}" for a, c in b["fordelar"])
    txt = f'''BESÖK/RING – {d["namn"]}, {d["adress"]}, {d["stad"]} · {d.get("telefon") or "inget nummer – gå förbi"}
Kanal: personligt besök eller samtal (enskild firma – inga säljmejl).
Visa sidan på mobilen: {lank}

1. Hälsa: "Hej, jag heter {s["namn"]} och bygger hemsidor åt lokala företag. Är det du som är ansvarig här?" (fråga efter {b["hej"]})
2. Beröm (konkret): {b["iakttagelse"]}
3. Problemet (ärligt): {b["problem"]}
4. Visa sidan: "Jag har redan byggt en åt er – titta." Låt dem scrolla själva.
5. Fyra vinster:
{ford}
6. Pris: {kr(s["engang"])} en gång – {b["prisJamforelse"]} – och {kr(s["manad"])}/mån för domän, drift och små ändringar. Exkl. moms – säg det om de frågar.
7. Tre steg: säg ja → säg vad ni vill ändra → live inom 7 dagar på egen adress{(" (" + d["pitch"]["doman"] + ")") if d["pitch"].get("doman") else ""}.
8. Fråga: "Vill ni att jag kör igång?" Nej → "Helt okej. Sidan ligger uppe till {b["psDatum"]} om ni ändrar er." Lämna nummer: {s["tel"]}.

Får jag mejla dig sidan? Bara om de säger ja – anteckna samtycket (datum, namn) i Kontoret.
'''
    out = ROT / "_foretag" / d["slug"] / "besok.txt"
    out.write_text(txt)
    return len(txt.split())


if __name__ == "__main__":
    if len(sys.argv) != 2:
        fel("ange slug")
    slug = sys.argv[1]
    d = json.loads((ROT / "_foretag" / slug / "data.json").read_text())
    s = json.loads((ROT / "_verktyg" / "saljare.json").read_text())
    if d["slug"] != slug:
        fel("slug i data.json stämmer inte med mappen")
    kontrollera(d)
    if d.get("prisVersion") == "2026-11" and s.get("gammal"):
        # Elliots beslut 16 dec: leads som fått erbjudande före 17 dec behåller sitt gamla pris.
        s.update({k: v for k, v in s["gammal"].items() if k != "not"})
    if d.get("typ") == "lyft":
        # Lyft/förbättrad hemsida: från 17 dec 9 990 kr + 749 kr/mån exkl. moms (gamla leads 6 900 + 349).
        s["engang"], s["manad"] = s.get("lyftEngang", s["engang"]), s.get("lyftManad", s["manad"])
    sida = bygg_sida(d, s)
    if d.get("kanal") == "besok":
        n = bygg_besok(d, s)
        print(f"OK {slug}: {sida.relative_to(ROT)} + besöksmanus ({n} ord) · {BAS_URL}/{slug}/#forslag")
    else:
        n = bygg_mejl(d, s)
        print(f"OK {slug}: {sida.relative_to(ROT)} + 3 mejl (mejl 1: {n} ord) · {BAS_URL}/{slug}/#forslag")
