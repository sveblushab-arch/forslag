#!/usr/bin/env python3
"""Bygger Shopify-temat "MDcards Signatur" av webbshop-versionen (mdcards-gavle/webbshop/index.html + assets).
Pris, lager och variant läses live från Shopify (snippets/md-data.liquid). Ut: shopify/mdcards-tema.zip"""
import re, shutil, zipfile, json
from pathlib import Path
R = Path(__file__).resolve().parent.parent; UT = R / "shopify" / "tema"
if UT.exists(): shutil.rmtree(UT)
for d in ["layout", "templates", "templates/customers", "snippets", "assets", "config", "locales", "sections"]: (UT / d).mkdir(parents=True)
src = (R / "webbshop" / "index.html").read_text()
# --- bilder → tema-assets (platt namn md-<sökväg med ->) ---
for f in (R / "bilder").rglob("*.webp"):
    rel = f.relative_to(R / "bilder")
    if rel.parts[0] == "arkiv": continue
    # produktbilder kommer från Shopify (produktimporten); temat tar bara med bilder som sidan själv använder
    if rel.parts[0] == "sort" and "../bilder/sort/" + rel.name not in src: continue
    shutil.copy(f, UT / "assets" / ("md-" + "-".join(rel.parts)))
for f in ["app.css", "app.js", "produkter.js", "instagram.js"]: shutil.copy(R / "assets" / f, UT / "assets" / f)
def liq(h):
    h = re.sub(r'\.\./bilder/([^"\']+?\.webp)', lambda m: "{{ 'md-" + m.group(1).replace("/", "-") + "' | asset_url }}", h)
    h = h.replace("Kortet dras först när vi bekräftat att allt finns i lager.", "Kort, Klarna, Apple Pay eller Google Pay i Shopifys säkra kassa.")
    h = h.replace(" Kortet dras först när vi bekräftat att boxen finns.", " Lagret uppdateras direkt från butiken.")
    return h
head_extra = re.search(r'(<link rel="preconnect".*?)<link rel="stylesheet"', src, re.S).group(1)
ld = re.search(r'<script type="application/ld\+json">.*?</script>', src, re.S).group(0)
LD = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"Store","name":"MDcards","description":"Pokémonbutik i Gävle: graderade och lösa kort, Elite Trainer Boxar, displayer och japanska boxar.","url":"https://mdcards.se/","image":"__IMG__","address":{"@type":"PostalAddress","streetAddress":"Norra Stapeltorgsgatan 11","postalCode":"803 20","addressLocality":"Gävle","addressCountry":"SE"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"11:00","closes":"19:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"10:00","closes":"19:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"10:00","closes":"16:00"}],"sameAs":["https://www.instagram.com/mdcards.se/"],"currenciesAccepted":"SEK"}, ensure_ascii=False).replace('"__IMG__"', "{{ 'md-butik.webp' | asset_url | prepend: 'https:' | json }}") + '</script>'
header = re.search(r'<header class="hd">.*?</header>', src, re.S).group(0)
tick = re.search(r'<div class="tick".*?</div></div>', src, re.S).group(0)
main = re.search(r'<main id="top">.*?</main>', src, re.S).group(0)
footer = re.search(r'<footer>.*?</footer>', src, re.S).group(0)
tail = re.search(r'</footer>\s*(<nav class="dock".*?)<script>window\.MD_MODE', src, re.S).group(1)
# header: ankare fungerar från alla sidor, varukorgen går till /cart utanför startsidan
header = re.sub(r'href="#(sortiment|presentkort|event|hitta)"', r'href="{% unless template.name == \'index\' %}/{% endunless %}#\1"', header)
header = header.replace('href="#top"', 'href="/"')
header = header.replace('<button class="cartb" type="button" aria-label="Varukorg">🛒 <b class="cartN">0</b></button>',
  '{% if template.name == \'index\' %}<button class="cartb" type="button" aria-label="Varukorg">🛒 <b class="cartN">0</b></button>{% else %}<a class="cartb" href="{{ routes.cart_url }}" aria-label="Varukorg">🛒 <b>{{ cart.item_count }}</b></a>{% endif %}')
footer = re.sub(r'<br><br><a href="\.\./admin\.html".*?</a>', '', footer, flags=re.S)
footer = footer.replace('<span style="opacity:.7">Förslag byggt av SveBlush</span>', '<a href="https://sveblush.shop/pages/hemsidor" style="color:inherit;opacity:.7">Hemsida av SveBlush</a>')
footer = footer.replace("</div></footer>", '<br><br><span style="opacity:.8">{% for p in shop.policies %}<a href="{{ p.url }}" style="color:inherit">{{ p.title }}</a>{% unless forloop.last %} · {% endunless %}{% endfor %}{% if shop.policies.size > 0 %} · {% endif %}<a href="{{ routes.cart_url }}" style="color:inherit">Varukorg</a> · © {{ "now" | date: "%Y" }} {{ shop.name }}</span></div></footer>')
layout = f'''<!DOCTYPE html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{{% if template.name == 'index' %}}MDcards – Pokémon-kort i Gävle | Handla online, hämta i butiken{{% else %}}{{{{ page_title }}}}{{% unless page_title contains 'MDcards' %}} | MDcards Gävle{{% endunless %}}{{% endif %}}</title>
<meta name="description" content="{{% if page_description %}}{{{{ page_description | escape }}}}{{% else %}}Pokémon-kort mitt i Gävle: graderade och lösa kort, Elite Trainer Boxar, displayer, kollektioner och japanska boxar. Norra Stapeltorgsgatan 11. Öppet alla dagar.{{% endif %}}">
<link rel="canonical" href="{{{{ canonical_url }}}}"><meta name="theme-color" content="#070b24">
<link rel="icon" href="{{{{ 'md-logo.webp' | asset_url }}}}">
<meta property="og:site_name" content="MDcards"><meta property="og:title" content="{{% if template.name == 'index' %}}MDcards – Pokémon-kort i Gävle{{% else %}}{{{{ page_title | escape }}}}{{% endif %}}"><meta property="og:url" content="{{{{ canonical_url }}}}">
{{% if product %}}<meta property="og:type" content="product"><meta property="og:image" content="https:{{{{ product.featured_image | image_url: width: 1200 }}}}">{{% else %}}<meta property="og:type" content="website"><meta property="og:image" content="https:{{{{ 'md-butik.webp' | asset_url }}}}">{{% endif %}}
{head_extra}{{{{ 'app.css' | asset_url | stylesheet_tag }}}}<style>.shopify-policy__container{{max-width:760px;margin:0 auto;padding:48px 20px 64px;line-height:1.65}}.shopify-policy__container h2{{font-size:clamp(20px,3vw,26px);margin:28px 0 8px}}.shopify-policy__title h1{{font-size:clamp(30px,5vw,44px)}}</style>
{{% if template.name == 'index' %}}{LD}{{% endif %}}
{{{{ content_for_header }}}}
</head><body>
{liq(header)}
{{% if template.name == 'index' %}}{liq(tick)}{{% endif %}}
{{{{ content_for_layout }}}}
{liq(footer)}
</body></html>'''
(UT / "layout/theme.liquid").write_text(layout)
index = liq(main) + "\n" + liq(tail) + '''
<script>window.MD_MODE="shop";window.MD_ASSET="{{ 'md-logo.webp' | asset_url | split: 'md-logo.webp' | first }}";window.MD_MEJL={{ shop.email | json }};</script>
{% render 'md-data' %}
<script>window.MD_EVS=[{%- for a in blogs.event.articles limit: 30 -%}{%- if a.metafields.custom.datum -%}{"t":{{ a.title | json }},"d":{{ a.metafields.custom.datum.value | date: '%Y-%m-%dT%H:%M' | json }},"typ":{{ a.tags.first | default: 'Event' | json }},"x":{{ a.excerpt_or_content | strip_html | strip | truncate: 280 | json }}},{%- endif -%}{%- endfor -%}];</script>
<script src="{{ 'produkter.js' | asset_url }}"></script><script src="{{ 'app.js' | asset_url }}"></script><script src="{{ 'instagram.js' | asset_url }}"></script>'''
(UT / "templates/index.liquid").write_text(index)
(UT / "snippets/md-data.liquid").write_text('''{%- comment -%} Live från Shopify: pris, lagersaldo (om det spåras), variant och bilder per produkt. Handle = id i produkter.js. {%- endcomment -%}
<script>window.MD_SHOP={ {%- paginate collections.all.products by 250 -%}{%- for p in collections.all.products -%}{%- assign v = p.selected_or_first_available_variant -%}
{{ p.handle | json }}:{"v":{{ v.id }},"pris":{{ v.price | divided_by: 100.0 }},"antal":{% if v.inventory_management == 'shopify' and v.inventory_policy == 'deny' %}{{ v.inventory_quantity }}{% else %}null{% endif %},"av":{{ p.available }},"namn":{{ p.title | json }},"typ":{{ p.type | json }},"gift":{{ p.gift_card? }},"bild":{% if p.featured_image %}{{ p.featured_image | image_url: width: 800 | json }}{% else %}null{% endif %},"bilder":[{% for im in p.images limit: 2 %}{{ im | image_url: width: 800 | json }}{% unless forloop.last %},{% endunless %}{% endfor %}],"vs":[{% for x in p.variants %}{"id":{{ x.id }},"t":{{ x.title | json }},"p":{{ x.price | divided_by: 100.0 }}}{% unless forloop.last %},{% endunless %}{% endfor %}],"text":{{ p.description | strip_html | strip | truncate: 400 | json }}}{% unless forloop.last %},{% endunless %}
{%- endfor -%}{%- endpaginate -%} };</script>''')
W = lambda inner: f'<main id="top"><section style="padding:48px 0 64px"><div class="wrap">{inner}</div></section></main>'
T = {
"product": W('''<div style="display:grid;gap:32px;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));align-items:start">
<div>{% for im in product.images limit: 4 %}<img src="{{ im | image_url: width: 900 }}" alt="{{ im.alt | default: product.title | escape }}" width="{{ im.width }}" height="{{ im.height }}" style="width:100%;height:auto;border-radius:18px;margin-bottom:14px" loading="{% if forloop.first %}eager{% else %}lazy{% endif %}">{% endfor %}</div>
<div><span class="typ">{{ product.type }}</span><h1 style="margin:6px 0 10px">{{ product.title }}</h1><p class="pr" style="font-size:30px;margin:0 0 6px">{{ product.selected_or_first_available_variant.price | money_without_currency | remove: '.00' | replace: ',', ' ' | append: ' kr' }}</p>
<p style="color:var(--mut);margin:0 0 18px">{% if product.gift_card? %}Skickas som kod till din e-post. Gäller på mdcards.se och i butiken.{% elsif product.available %}{% if product.selected_or_first_available_variant.inventory_management == 'shopify' and product.selected_or_first_available_variant.inventory_quantity <= 3 %}Få kvar i butiken{% else %}Finns i butiken{% endif %}{% else %}Slut just nu{% endif %}</p>
{% form 'product', product %}{% if product.has_only_default_variant %}<input type="hidden" name="id" value="{{ product.selected_or_first_available_variant.id }}">{% else %}<label for="v">{{ product.options.first }}</label><select id="v" name="id">{% for v in product.variants %}<option value="{{ v.id }}"{% unless v.available %} disabled{% endunless %}>{% if product.gift_card? %}{{ v.price | money_without_currency | remove: '.00' | replace: ',', ' ' | append: ' kr' }}{% else %}{{ v.title }} · {{ v.price | money_without_currency | remove: '.00' | replace: ',', ' ' | append: ' kr' }}{% endif %}</option>{% endfor %}</select>{% endif %}
<input type="hidden" name="quantity" value="1">{% if product.available %}<button class="btn red" type="submit" name="add" style="margin-top:14px">Lägg i varukorgen</button><div style="margin-top:12px;max-width:360px">{{ form | payment_button }}</div>{% else %}<p><a class="btn ghost" href="/#sortiment">Se vad som finns i butiken</a></p>{% endif %}{% endform %}
<div style="margin-top:24px;line-height:1.6">{{ product.description }}</div><p style="margin-top:24px"><a href="/#sortiment">← Till hela hyllan</a></p></div></div>
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Product","name":{{ product.title | json }},{% if product.featured_image %}"image":{{ product.featured_image | image_url: width: 1200 | prepend: "https:" | json }},{% endif %}"offers":{"@type":"Offer","priceCurrency":{{ cart.currency.iso_code | json }},"price":{{ product.price | divided_by: 100.0 | json }},"availability":"https://schema.org/{% if product.available %}InStock{% else %}OutOfStock{% endif %}"}}</script>'''),
"cart": W('''<h1>Varukorg</h1>{% if cart.item_count > 0 %}<form action="{{ routes.cart_url }}" method="post">{% for i in cart.items %}<div class="ci" style="display:flex;gap:14px;align-items:center;margin:12px 0">{% if i.image %}<img src="{{ i.image | image_url: width: 160 }}" alt="" width="64" height="64" style="border-radius:10px;object-fit:cover">{% endif %}<div style="flex:1"><a href="{{ i.url }}"><b>{{ i.product.title }}</b></a>{% unless i.product.has_only_default_variant %}<br><small>{{ i.variant.title }}</small>{% endunless %}<br><small>{{ i.final_line_price | money_without_currency | remove: '.00' | replace: ',', ' ' | append: ' kr' }}</small></div><input type="number" name="updates[]" value="{{ i.quantity }}" min="0" max="2" aria-label="Antal" style="width:64px"></div>{% endfor %}
<p style="font-size:20px"><b>Delsumma: {{ cart.total_price | money_without_currency | remove: '.00' | replace: ',', ' ' | append: ' kr' }}</b></p><p style="color:var(--mut)">Hämta i butiken eller PostNord väljer du i kassan. Presentkort och rabattkoder löses in där.</p><button class="btn ghost" type="submit" name="update">Uppdatera</button> <button class="btn red" type="submit" name="checkout">Till kassan</button></form>{% else %}<p>Varukorgen är tom.</p><p><a class="btn" href="/#sortiment">Till hyllan</a></p>{% endif %}'''),
"collection": W('''<h1>{{ collection.title }}</h1>{% paginate collection.products by 48 %}<div style="display:grid;gap:18px;grid-template-columns:repeat(auto-fill,minmax(180px,1fr))">{% for p in collection.products %}<a href="{{ p.url }}" style="color:inherit"><img src="{{ p.featured_image | image_url: width: 400 }}" alt="{{ p.title | escape }}" loading="lazy" style="width:100%;border-radius:14px"><b>{{ p.title }}</b><br><small>{{ p.price | money_without_currency | remove: '.00' | replace: ',', ' ' | append: ' kr' }}{% unless p.available %} · Slut{% endunless %}</small></a>{% endfor %}</div>{{ paginate | default_pagination }}{% endpaginate %}'''),
"list-collections": W('''<h1>Kategorier</h1><ul>{% for c in collections %}<li><a href="{{ c.url }}">{{ c.title }}</a></li>{% endfor %}</ul>'''),
"search": W('''<h1>Sök</h1><form action="{{ routes.search_url }}"><input type="search" name="q" value="{{ search.terms | escape }}" placeholder="Sök kort eller box" aria-label="Sök"> <button class="btn sm" type="submit">Sök</button></form>{% if search.performed %}<p>{{ search.results_count }} träffar</p><ul>{% for r in search.results %}<li><a href="{{ r.url }}">{{ r.title }}</a>{% if r.price %} · {{ r.price | money_without_currency | remove: '.00' | replace: ',', ' ' | append: ' kr' }}{% endif %}</li>{% endfor %}</ul>{% endif %}'''),
"page": W('''<h1>{{ page.title }}</h1><div style="line-height:1.6;max-width:760px">{{ page.content }}</div>{% if page.handle == 'contact' or page.handle == 'kontakt' %}<div style="max-width:560px;margin-top:24px">{% form 'contact' %}{% if form.posted_successfully? %}<p class="note ok">Tack! Vi svarar så snart vi kan.</p>{% endif %}{{ form.errors | default_errors }}<label for="cn">Namn</label><input id="cn" name="contact[name]" autocomplete="name" required><label for="ce">E-post</label><input id="ce" type="email" name="contact[email]" autocomplete="email" required><label for="cm">Meddelande</label><textarea id="cm" name="contact[body]" rows="5" required></textarea><button class="btn red" type="submit" style="margin-top:14px">Skicka</button>{% endform %}<p style="margin-top:18px;color:var(--mut)">Butiken: Norra Stapeltorgsgatan 11, 803 20 Gävle. Öppet alla dagar.</p></div>{% endif %}'''),
"blog": W('<h1>{{ blog.title }}</h1>{% for a in blog.articles %}<p><a href="{{ a.url }}"><b>{{ a.title }}</b></a><br><small>{{ a.published_at | date: "%Y-%m-%d" }}</small></p>{% endfor %}'),
"article": W('<h1>{{ article.title }}</h1><div style="line-height:1.6;max-width:760px">{{ article.content }}</div>'),
"404": W('<h1>Sidan finns inte</h1><p>Kortet du letar efter kanske redan är sålt.</p><p><a class="btn" href="/#sortiment">Till hyllan</a></p>'),
}
for k, v in T.items(): (UT / f"templates/{k}.liquid").write_text(v)
(UT / "templates/gift_card.liquid").write_text('''{% layout none %}<!DOCTYPE html><html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Presentkort {{ gift_card.balance | money_without_currency | remove: '.00' | replace: ',', ' ' | append: ' kr' }} | MDcards</title>{{ 'app.css' | asset_url | stylesheet_tag }}{{ content_for_header }}</head>
<body><main id="top"><section style="padding:48px 0"><div class="wrap" style="max-width:560px;text-align:center"><img src="{{ 'md-logo.webp' | asset_url }}" alt="MDcards" width="96" height="96" style="border-radius:50%"><h1>Presentkort från MDcards</h1>
<p style="font-size:34px;margin:8px 0"><b>{{ gift_card.balance | money_without_currency | remove: '.00' | replace: ',', ' ' | append: ' kr' }}</b></p>{% if gift_card.balance != gift_card.initial_value %}<p>Ursprungligt värde {{ gift_card.initial_value | money_without_currency | remove: '.00' | replace: ',', ' ' | append: ' kr' }}</p>{% endif %}
<p>Kod: <b style="font-size:22px;letter-spacing:2px">{{ gift_card.code | format_code }}</b></p>{% if gift_card.expired %}<p>Presentkortet har gått ut.</p>{% elsif gift_card.expires_on %}<p>Gäller till {{ gift_card.expires_on | date: "%Y-%m-%d" }}</p>{% endif %}
<div id="qr" style="display:inline-block;background:#fff;padding:12px;border-radius:12px;margin:12px 0"></div><p>Lös in koden i kassan på mdcards.se eller visa den i butiken på Norra Stapeltorgsgatan 11 i Gävle.</p>
<p><a class="btn" href="{{ shop.url }}">Till butiken</a> <button class="btn ghost" type="button" onclick="window.print()">Skriv ut</button></p></div></section></main>
<script src="{{ 'vendor/qrcode.js' | shopify_asset_url }}"></script><script>new QRCode(document.getElementById("qr"),{text:{{ gift_card.qr_identifier | json }},width:140,height:140});</script></body></html>''')
(UT / "templates/password.liquid").write_text('''{% layout none %}<!DOCTYPE html><html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>MDcards öppnar snart</title>{{ 'app.css' | asset_url | stylesheet_tag }}{{ content_for_header }}</head>
<body><main id="top"><section style="padding:64px 0"><div class="wrap" style="max-width:520px;text-align:center"><img src="{{ 'md-logo.webp' | asset_url }}" alt="MDcards" width="110" height="110" style="border-radius:50%"><h1>Webbshoppen öppnar snart</h1><p>Butiken på Norra Stapeltorgsgatan 11 i Gävle är öppen alla dagar.</p>{% if shop.password_message != blank %}<p>{{ shop.password_message }}</p>{% endif %}
<details style="margin-top:24px"><summary>Lösenord</summary>{% form 'storefront_password' %}{{ form.errors | default_errors }}<label for="pw">Lösenord</label><input id="pw" type="password" name="password" autocomplete="current-password"> <button class="btn sm" type="submit">Gå in</button>{% endform %}</details></div></section></main></body></html>''')
(UT / "config/settings_schema.json").write_text(json.dumps([{"name": "theme_info", "theme_name": "MDcards Signatur", "theme_version": "1.3.1", "theme_author": "SveBlush", "theme_documentation_url": "https://sveblush.shop/pages/hemsidor", "theme_support_url": "https://sveblush.shop/pages/hemsidor"}], ensure_ascii=False, indent=1))
(UT / "config/settings_data.json").write_text('{"current":{}}')
(UT / "locales/sv.default.json").write_text(json.dumps({"general": {"password_page": {"login_form_heading": "Lösenord"}}}, ensure_ascii=False))
z = R / "shopify" / "mdcards-tema.zip"
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
    for x in sorted(UT.rglob("*")):
        if x.is_file(): f.write(x, x.relative_to(UT))
print("tema:", z, round(z.stat().st_size / 1e6, 1), "MB,", len(list((UT / "assets").iterdir())), "assets")
