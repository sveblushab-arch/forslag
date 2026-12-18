#!/usr/bin/env python3
"""Sajtkoll för Lyft-paketet (Elliots ja 1 dec): mäter ett företags BEFINTLIGA hemsida.

Användning:
  python3 _verktyg/sajtkoll.py <slutlig-url> <html-fil> [--idag ÅÅÅÅ]

<slutlig-url> = adressen sidan faktiskt hamnade på (Firecrawl metadata.url / sourceURL efter
omdirigering), inte den du skrev in. <html-fil> = rå HTML (Firecrawl formats: ["rawHtml"]).

Skriver JSON: {url, poang, lyftKandidat, modernByggare, brister: [{kod, poang, mejl, bevis}]}.
Bara brister som går att se i koden räknas. Texten i "mejl" får användas ordagrant i mejl.problem
(max två brister i mejlet). Allt annat (fart, hur det ser ut) får bara skrivas om du själv har
öppnat sidan i mobilbredd och sett det.

Lyft-kandidat = poäng 3 eller mer OCH minst en stark brist (ej mobilanpassad, osäker anslutning
eller gammal teknik). Moderna byggare (Wix, Squarespace, Webflow, Shopify, nya WordPress-teman)
med viewport räknas sällan som kandidater – hoppa över dem om inget starkt finns.
"""
import json, re, sys, datetime

STARKA = {"ej_mobil", "osaker", "gammal_teknik", "noindex", "fel_canonical", "tel_utland", "tel_annat_nummer"}


def koll(url, html, idag=None):
    idag = idag or datetime.date.today().year
    h = html.lower()
    # Lärdom 8 dec: Firecrawl lägger in innehållet i inbäddade iframes (t.ex. Recos omdömeswidget) i rawHtml.
    # Widgetens egen <meta name="robots" content="noindex"> lästes som företagets – falska noindex-larm
    # på Rafals Bygg och Putsade Fönster 7 dec. Ta bort inbäddade dokument och läs meta bara i sidans <head>.
    h = re.sub(r'(<[^>]*data-original-tag=["\']iframe["\'][^>]*>)\s*<!doctype html.*?</html>', r'\1', h, flags=re.S)
    slut = h.find("</head>")
    head = h[:slut] if slut > 0 else h
    brister = []

    def add(kod, p, mejl, bevis):
        brister.append({"kod": kod, "poang": p, "mejl": mejl, "bevis": bevis})

    gen = re.search(r'<meta[^>]+name=["\']generator["\'][^>]+content=["\']([^"\']+)', head)
    generator = gen.group(1) if gen else ""
    modern = any(x in h for x in ("wix.com", "static.parastorage", "squarespace", "webflow", "cdn.shopify", "framer.com"))
    # Lärdom 18 dec (Vitis Städ): viewport utan citattecken (<meta name=viewport ...>) gav falskt ej_mobil.
    viewport = re.search(r'<meta[^>]+name=["\']?viewport\b', head) is not None

    if not viewport:
        add("ej_mobil", 3,
            "När jag öppnade er hemsida i mobilen var den inte anpassad för mobil, så texten blir liten och man får zooma för att läsa.",
            "ingen <meta name=viewport>")
    if url.lower().startswith("http://"):
        add("osaker", 2,
            "Er hemsida saknar säker anslutning, så webbläsaren visar \"Inte säker\" för den som besöker den.",
            f"slutlig adress {url}")
    gammalt = []
    if "<frameset" in h or re.search(r"<frame\s", h):
        gammalt.append("ramar (frameset)")
    if re.search(r"\.swf\b|shockwave-flash", h):
        gammalt.append("Flash")
    if len(re.findall(r"<font\b", h)) >= 3:
        gammalt.append("<font>-taggar")
    if len(re.findall(r"<table[^>]+width=", h)) >= 3 and not viewport:
        gammalt.append("tabellayout")
    jq = re.search(r"jquery[.-]?(1\.[0-8])(?:\.\d+)?(?:\.min)?\.js", h)
    if jq:
        gammalt.append(f"jQuery {jq.group(1)}")
    if "frontpage" in generator or "dreamweaver" in h or "microsoft word" in generator:
        gammalt.append(generator or "Dreamweaver")
    if gammalt:
        add("gammal_teknik", 2,
            "Er hemsida är byggd med äldre teknik, och sådana sidor fungerar ofta dåligt på dagens mobiler.",
            ", ".join(gammalt))

    ar = [int(a) for a in re.findall(r"(?:©|&copy;|copyright)\s*(?:\d{4}\s*[-–]\s*)?((?:19|20)\d{2})", h)]
    if ar and max(ar) <= idag - 3:
        add("gammalt_ar", 1,
            f"I sidfoten står © {max(ar)}, så det ser ut som att sidan inte har uppdaterats på några år.",
            f"©-år {max(ar)}")

    # Lärdom 18 dec (KC Städ, Laodicea): CSS-färger (#054067) och rgb-tal i <style>/<script> lästes som telefonnummer.
    synlig = re.sub(r"<(style|script)\b.*?</\1>", " ", h, flags=re.S)
    tel_text = re.search(r"(?<![#\w.,])0\d{1,3}[- ]?\d{2,3}[ ]?\d{2}[ ]?\d{2}\b", re.sub(r"<[^>]+>", " ", synlig))
    if tel_text and 'href="tel:' not in h and "href='tel:" not in h:
        add("tel_ej_klick", 1,
            "Telefonnumret går inte att trycka på i mobilen, så den som vill ringa får skriva av det.",
            f"nummer {tel_text.group(0)} utan tel:-länk")

    # Lärdom 7 dec: Rafals Bygg och Putsade Fönster hade "noindex" i en robots-meta (ofta två
    # SEO-tillägg som krockar). Google följer den mest restriktiva taggen = sidan visas inte.
    # Stark brist: syns i koden och kostar alla som söker på dem.
    robots = re.findall(r'<meta[^>]+name=["\'](?:robots|googlebot)["\'][^>]+content=["\']([^"\']+)', head)
    robots += re.findall(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+name=["\'](?:robots|googlebot)["\']', head)
    if any("noindex" in r for r in robots):
        add("noindex", 3,
            "Er startsida har en rad i koden som ber Google att inte visa den i sökresultaten.",
            "meta robots: " + " | ".join(robots))
    # format-detection telephone=no gör att iPhone inte gör nummer i texten tryckbara.
    if re.search(r'<meta[^>]+name=["\']format-detection["\'][^>]+telephone=no', head) and 'href="tel:' not in h and "href='tel:" not in h:
        add("tel_blockerad", 1,
            "Telefonnumret går inte att trycka på i mobilen, så den som vill ringa får skriva av det.",
            "format-detection telephone=no och ingen tel:-länk")

    # Lärdom 8 dec (Björns Autoservice): telefonnumret var länkat som en vanlig webbadress
    # (href="0433-12530" → bjornsautoservice.se/0433-12530 = 404). Ett tryck ger en felsida i stället för ett samtal.
    trasig = re.search(r'href=["\']((?!tel:|mailto:|sms:)[^"\']*?\b0\d{1,3}[- ]?\d{2,3}[ ]?\d{2}[ ]?\d{1,2}\b)["\']', h)
    if trasig:
        add("tel_trasig", 2,
            "Trycker man på telefonnumret på er sida öppnas en webbadress i stället för ett samtal.",
            f"telefonlänk utan tel: – href=\"{trasig.group(1)}\" (öppna adressen och kontrollera att den ger fel innan det skrivs i mejlet)")

    # Lärdom 15 dec (ASL Service): canonical pekade på en testdomän – Google får en annan adress som "riktig".
    from urllib.parse import urlparse
    vard = lambda u: (urlparse(u).hostname or "").lower().removeprefix("www.")
    can = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)', head) or \
        re.search(r'<link[^>]+href=["\']([^"\']+)["\'][^>]+rel=["\']canonical["\']', head)
    if can and can.group(1).startswith("http") and vard(can.group(1)) != vard(url):
        add("fel_canonical", 2,
            "Er sida säger till Google att den riktiga adressen är en annan webbplats.",
            f"canonical → {can.group(1)} (sidan ligger på {vard(url)})")

    # Lärdom 15 dec (Polar Comfort, Projektgruppen): tel:-länken ringer ett annat nummer än det som står i texten,
    # eller ett utländskt nummer. Läses i originalets skiftläge.
    siffror = lambda s: re.sub(r"\D", "", s)
    for m in re.finditer(r'<a[^>]+href=["\']tel:([^"\']+)["\'][^>]*>(.*?)</a>', html, flags=re.S | re.I):
        href, text = m.group(1), re.sub(r"<[^>]+>", " ", m.group(2))
        nr = siffror(href)
        if href.strip().startswith("+") and not nr.startswith("46"):
            add("tel_utland", 3, "Ring-knappen på er sida ringer ett utländskt nummer.", f"tel:{href} ('{text.strip()[:40]}')")
            break
        tm = re.search(r"\+?\d[\d \-–]{5,}\d", text)
        tnr = siffror(tm.group(0)) if tm else ""
        if len(tnr) >= 7:
            a = nr[2:] if nr.startswith("46") else nr.lstrip("0")
            b = tnr[2:] if tnr.startswith("46") else tnr.lstrip("0")
            if a.lstrip("0") != b.lstrip("0"):
                add("tel_annat_nummer", 3, "Numret på er sida ringer ett annat nummer än det som står.", f"'{text.strip()[:40]}' → tel:{href}")
                break

    if not re.search(r'<meta[^>]+name=["\']description["\']', head):
        add("ingen_beskrivning", 1,
            "Sidan saknar en beskrivning för Google, så sökresultatet visar slumpmässig text.",
            "ingen <meta name=description>")

    poang = sum(b["poang"] for b in brister)
    starka = any(b["kod"] in STARKA for b in brister)
    if modern and viewport:
        poang = max(0, poang - 2)
    return {
        "url": url,
        "poang": poang,
        "lyftKandidat": poang >= 3 and starka,
        "modernByggare": bool(modern),
        "generator": generator,
        "brister": brister,
    }


def main():
    a = sys.argv[1:]
    idag = None
    if "--idag" in a:
        i = a.index("--idag"); idag = int(a[i + 1]); del a[i:i + 2]
    if len(a) != 2:
        print(__doc__); sys.exit(2)
    raw = open(a[1], "rb").read()
    # Lärdom 18 dec: curl utan --compressed sparar gzip – avkoda i stället för att ge falska larm.
    if raw[:2] == b"\x1f\x8b":
        import gzip
        raw = gzip.decompress(raw)
    html = raw.decode("utf-8", errors="replace")
    print(json.dumps(koll(a[0], html, idag), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
