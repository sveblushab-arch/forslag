"""Engångsfrö 18 dec 2026: lägger status för befintliga leads i _verktyg/leads.json.
Källa: claude/status.md (avsnitten SKICKADE/Skickade, spärrlistan, Öppet just nu) per 18 dec 19:30.
Körs en gång. Därefter uppdaterar körningarna leads.json direkt."""
import json, os, glob

SKICKAT = {
    "2026-12-07": ["norrkopings-cykel-motorcentrum", "amg-bilservice-tygelsjo", "putsade-fonster-lund", "rafals-bygg-sundsvall", "wallons-motor-kungsor", "motala-cykelaffar", "five-star-stad-lund"],
    "2026-12-08": ["bjorns-autoservice-markaryd", "flyinge-bil", "clean-and-sweep-karlstad", "24-flytt-stad-arboga", "norrkoping-allstad", "rammakaren-borensberg", "dalab-stad-halmstad"],
    "2026-12-09": ["house-of-beauty-nykoping", "femettans-bilservice-hjo", "bilverkstan-i-varnamo", "dackplus-kalix"],
    "2026-12-10": ["ludvika-gummiverkstad", "vasterdala-dack-dala-jarna", "dackhuset-uppsala", "malmlings-bil-sater", "sala-motorcenter", "soders-bil-kristianstad", "varmlands-bilteknik-karlstad", "jk-bilexperten-tranas"],
    "2026-12-11": ["rent-i-hoga-kusten-ullanger", "marklunds-maleri-skelleftea", "adelof-stad-tranas", "scent-of-clean-tenhult", "operamini-gotene", "ab-kvalitet-akersberga", "sedin-bygg-frolunda", "sarves-ulricehamn", "4-vaggar-stockholm"],
    "2026-12-14": ["klart-rent-malmo", "all-stad-malmo", "lundby-stadhjalp-goteborg", "gottfridssons-borgholm", "villoeco-marsta", "fonsterputskompaniet-molndal", "victoria-golv-solna", "clean-choice-taby", "wrandings-rormokeri-balsta"],
    "2026-12-15": ["polar-comfort-alvsbyn", "di-mas-nacka", "bb-stadservice-kungens-kurva", "rendropp-handen", "stadservice-falkenberg", "asl-service-borlange", "sbs-flytt-stad-kristianstad", "smidig-flytt-365-eskilstuna", "projektgruppen-sormland-strangnas"],
    "2026-12-16": ["greenstadbyran-partille", "homever-varmdo", "seniorproffsen-vasteras", "gredox-tomelilla", "gefleborgs-flyttservice-gavle", "ita-elteknik-ekero", "el-strandh-vasterhaninge", "el-fast-goteborg", "dufab-hus-malmo"],
    "2026-12-17": ["umea-cleaning-crew-umea", "valstadarna-enkoping", "bostadsskotarna-uppsala", "larssons-louge-gnesta", "tms-allservice-virserum", "pedanten-boras", "maximalt-rent-helsingborg", "stark-service-fonsterputs-hoganas"],
    "2026-12-18": ["solid-el-saltsjobaden", "adra-flytt-stad-uddevalla", "harporten-varberg", "icon-halmstad", "salong-finess-skovde", "frisorerna-pa-garden-gavle", "salong-skvallertorget-norrkoping", "eccellente-stad-och-flytt-staffanstorp", "hs-stad-asarum", "hair-cut-gotland-visby", "marielles-hudvard-sundsvall", "harteamet-sodertalje", "salt-studio-karlshamn", "hair-creative-ornskoldsvik"],
}
NED = {"2026-12-07": "2026-12-21", "2026-12-08": "2026-12-22", "2026-12-09": "2026-12-23", "2026-12-10": "2026-12-24",
       "2026-12-11": "2026-12-25", "2026-12-14": "2026-12-28", "2026-12-15": "2026-12-29", "2026-12-16": "2026-12-30",
       "2026-12-17": "2026-12-31", "2026-12-18": "2027-01-01"}
SPECIAL = {
    "mdcards-gavle": {"stage": "Kund", "notering": "Betalade 8 dec (Stripe). Kvar: referens-ja, live-datum."},
    "motala-cykelaffar": {"stage": "Svar", "notering": "Sa ja 8 dec. Ring Mats 0141-21 18 89: tider, cykelmärken, egna bilder.", "sidan_ned": None},
    "tristart-bilverkstad": {"stage": "Svar", "notering": "Intresserade efter samtal 7 dec.", "sidan_ned": None},
    "atta-abrahim-kalltorp": {"stage": "Svar", "notering": "Sa ja 30 nov. Väntar på material (logga, bilder, namn).", "sidan_ned": None},
    "bostadsskotarna-uppsala": {"notering": "Öppnade sidan 17 dec 09:48 från Uppsala. Ring 018-12 12 27."},
    "klart-rent-malmo": {"notering": "Öppnade sidan 18 dec 12:06 från Malmö. Ring."},
    "harteamet-sodertalje": {"stage": "Avförd", "notering": "Mejlet studsade 18 dec (adressen finns inte). Får ringas: 08-550 615 00."},
    "alles-fonsterputs-varberg": {"stage": "Väntar", "notering": "Svag Lyft, ska inte skickas."},
    "hobbyshopen-gavle": {"stage": "Besök", "notering": "Enskild firma, besöksläge. Betalningslänk finns."},
    "animefigurer": {"stage": "Nej tack", "notering": "Nej på hemsida 17 dec (ägaren har egen webbyrå). Högst ett videoerbjudande."},
    "arts-tcg-boras": {"stage": "Byggd", "notering": "Förslag v2 live 17 dec. Elliot skickar DM själv. Pris ej satt."},
    "the-swedish-fish": {"stage": "Byggd", "notering": "Förslag live 17 dec (v4). Elliot skickar DM själv."},
    "kronholms-bil-gummi-bergshamra": {"skickat": "2026-12-02", "sidan_ned": "2026-12-23", "notering": "Öppnade sidan 2 dec. Ring."},
    "johnnys-dackservice-hammaro": {"skickat": "2026-12-02", "sidan_ned": "2026-12-23", "notering": "Öppnade sidan 2 dec. Ring."},
    "hellstrom-bil-skorped": {"skickat": "2026-11-30", "sidan_ned": "2026-12-21", "notering": "Öppnade sidan 4 gånger. Ring först."},
    "bruzaholms-bil": {"skickat": "2026-11-30", "sidan_ned": "2026-12-21", "notering": "Öppnade sidan 30 nov. Ring."},
    "fordonscenter-surahammar": {"skickat": "2026-11-30", "sidan_ned": "2026-12-21", "notering": "Öppnade sidan 30 nov. Ring."},
    "svegs-bil-plat": {"stage": "Mejl skickat", "skickat": "2026-11-25", "notering": "Tråden har meddelanden som connectorn inte visar. Kolla i Gmail."},
}

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = {}
for f in sorted(glob.glob(os.path.join(root, "_foretag/*/data.json"))):
    slug = f.split(os.sep)[-2]
    rec = {"stage": "Byggd"}
    for d, slugs in SKICKAT.items():
        if slug in slugs:
            rec.update(stage="Mejl skickat", skickat=d, sidan_ned=NED[d])
    rec.update(SPECIAL.get(slug, {}))
    if slug in ("solid-el-saltsjobaden", "adra-flytt-stad-uddevalla"):
        rec["sidan_ned"] = "2026-12-31"
    if rec.get("skickat") and rec["stage"] == "Byggd":
        rec["stage"] = "Mejl skickat"
    if slug in ("tcgswap", "referens", "me-bilverkstad", "wahras-salong"):
        rec = {"stage": "Referens"}
    out[slug] = rec
json.dump(out, open(os.path.join(root, "_verktyg/leads.json"), "w"), ensure_ascii=False, indent=1)
print(len(out), "leads")
