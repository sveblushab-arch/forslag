#!/usr/bin/env python3
"""Gör en produkt-CSV för MDcards Shopify (import: Produkter → Importera) från assets/produkter.js.
Handle = id i produkter.js, så att temat kan para ihop Shopify (pris/lager/variant) med sidans rika data."""
import csv, json, html, sys
d = json.load(open(sys.argv[1] if len(sys.argv) > 1 else "/tmp/md_p.json"))
P, SET = d["P"], d["SET"]
BAS = "https://forslag.sveblush.shop/mdcards-gavle/bilder/"
TYP = {"grad": "Graderat kort", "kort": "Löst kort", "etb": "Elite Trainer Box", "kol": "Kollektion", "boo": "Booster och display"}
COLS = ["Handle", "Title", "Body (HTML)", "Vendor", "Type", "Tags", "Published", "Option1 Name", "Option1 Value",
        "Variant SKU", "Variant Inventory Tracker", "Variant Inventory Qty", "Variant Inventory Policy",
        "Variant Fulfillment Service", "Variant Price", "Variant Requires Shipping", "Variant Taxable",
        "Image Src", "Image Position", "Image Alt Text", "Gift Card", "SEO Title", "SEO Description", "Status"]
e = html.escape
def kropp(p):
    r = []
    if p.get("kort"):
        rad = [("Set", p.get("kset")), ("Nummer", p.get("nr")), ("Sällsynthet", p.get("sall")), ("Språk", p.get("sprak")), ("Gradering", p.get("grad"))]
        r.append("<ul>" + "".join(f"<li><b>{k}:</b> {e(str(v))}</li>" for k, v in rad if v) + "</ul>")
        r.append("<p>" + ("Graderat kort, ett exemplar. Bilderna visar just det här kortet." if p.get("grad") else "Ett exemplar. Bilderna visar just det här kortet.") + "</p>")
    if p.get("inn"):
        ord_ = "boxen" if p["typ"] == "etb" else "förpackningen"
        r.append(f"<h3>Vad finns i {ord_}</h3><ul>" + "".join(
            f"<li>{e(str(x[1])) + ' ' if x[1] is not None else ''}{e(x[2])}{' – ' + e(x[3]) if len(x) > 3 and x[3] else ''}</li>" for x in p["inn"]) + "</ul>")
    s = p.get("set")
    if s:
        r.append("<h3>Om setet</h3><ul>" + "".join(f"<li><b>{k}:</b> {e(str(v))}</li>" for k, v in
                 [("Serie", s.get("serie")), ("Släpptes", s.get("release")), ("I varje paket", s.get("paket"))] if v) + "</ul>")
        if s.get("om"): r.append(f"<p>{e(s['om'])}</p>")
    if p.get("info"): r.append(f"<p>{e(p['info'])}</p>")
    r.append("<p>Hämta i butiken på Norra Stapeltorgsgatan 11 i Gävle eller få det hemskickat.</p>")
    return "".join(r)
rows = []
for p in P:
    namn = p["namn"] + (f" – {p['grad']}" if p.get("grad") else "") + (f" {p['nr']}" if p.get("kort") and p.get("nr") else "")
    if not p.get("kort") and p.get("sort"): namn = f"{p['namn']} ({p['sort']})" if p["sort"] not in p["namn"] else p["namn"]
    tags = ["typ:" + p["typ"]] + ([p["kset"]] if p.get("kset") else []) + ([SET.get(p["kod"], p["kod"])] if p.get("kod") else []) + ([p["sprak"]] if p.get("sprak") else [])
    bilder = p.get("bilder") or [p["bild"]]
    sp = p.get("antal") is not None
    base = {"Handle": p["id"], "Title": namn, "Body (HTML)": kropp(p), "Vendor": "Pokémon", "Type": TYP[p["typ"]],
            "Tags": ", ".join(dict.fromkeys(tags)), "Published": "TRUE", "Option1 Name": "Title", "Option1 Value": "Default Title",
            "Variant SKU": p["id"], "Variant Inventory Tracker": "shopify" if sp else "", "Variant Inventory Qty": p["antal"] if sp else "",
            "Variant Inventory Policy": "deny", "Variant Fulfillment Service": "manual", "Variant Price": p["pris"] if p.get("pris") else "",
            "Variant Requires Shipping": "TRUE", "Variant Taxable": "TRUE", "Gift Card": "FALSE",
            "SEO Title": f"{namn} | MDcards Gävle", "SEO Description": f"{namn} hos MDcards i Gävle. Handla online, hämta i butiken eller få det hemskickat.",
            "Status": "active" if p.get("pris") else "draft"}
    for i, b in enumerate(bilder):
        r = dict(base) if i == 0 else {"Handle": p["id"]}
        r.update({"Image Src": BAS + b + ".webp", "Image Position": i + 1, "Image Alt Text": p["namn"] + (" – baksida" if i else "")})
        rows.append(r)
# presentkort (Shopify-presentkort, koden mejlas till köparen)
for i, b in enumerate([200, 500, 1000]):
    r = {"Handle": "presentkort", "Option1 Name": "Belopp", "Option1 Value": f"{b} kr", "Variant SKU": f"presentkort-{b}",
         "Variant Price": b, "Variant Inventory Policy": "deny", "Variant Fulfillment Service": "manual",
         "Variant Requires Shipping": "FALSE", "Variant Taxable": "FALSE", "Gift Card": "TRUE"}
    if i == 0:
        r.update({"Title": "Presentkort MDcards", "Body (HTML)": "<p>Koden mejlas direkt. Lös in den online på mdcards.se eller i butiken på Norra Stapeltorgsgatan 11 i Gävle.</p>",
                  "Vendor": "MDcards", "Type": "Presentkort", "Tags": "typ:presentkort", "Published": "TRUE", "Status": "active",
                  "Image Src": BAS + "logo.webp", "Image Position": 1, "Image Alt Text": "Presentkort MDcards"})
    rows.append(r)
w = csv.DictWriter(open(sys.argv[2] if len(sys.argv) > 2 else "shopify/produkter.csv", "w", newline="", encoding="utf-8"), fieldnames=COLS)
w.writeheader(); [w.writerow({k: r.get(k, "") for k in COLS}) for r in rows]
print(len(P), "produkter +presentkort,", len(rows), "rader;", sum(1 for p in P if p.get("antal") is None), "utan lagersaldo (spåras inte)")
