"""Bygger _valv/Leads/Dashboard.md: Elliots översikt i Obsidian (glas-temat i snippeten sveblush-glass.css).
Anropas av leads_valv.py. Bara siffror som går att räkna ur leads.json och data.json; inga belopp
(repot är publikt och vad kunder betalat visas aldrig). Day After Court visas via en inbäddad not som bara
finns i Elliots valv (Day After Court.md), inte i repot."""
import json, os, glob, datetime, html
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "_valv/Leads/Dashboard.md")
NU = datetime.datetime.utcnow() + datetime.timedelta(hours=1)  # Stockholm vintertid
IDAG = NU.date()
CORE = ('<div class="sb-core" aria-hidden="true"><div class="sb-core-3d">'
        '<i class="r1"></i><i class="r2"></i><i class="r3"></i><b></b>'
        '<em class="o1"></em><em class="o2"></em><em class="o3"></em></div></div>')
MAN = ["jan", "feb", "mars", "apr", "maj", "juni", "juli", "aug", "sep", "okt", "nov", "dec"]

AGENTER = [
    ("Inkorg", "varje timme 07:37–20:37"),
    ("Daglig körning (Del A)", "vardagar 03:23"),
    ("Utskick (Del B)", "vardagar 09:23 och 13:23"),
    ("Eftermiddagsjakt", "vardagar 15:41"),
    ("Trafik", "tis och tor 14:13"),
    ("Sajtkoll och design", "måndagar 10:47"),
    ("Veckoanalys", "söndagar 10:17"),
    ("Obsidian-synk", "varje dag 07:43"),
]


def e(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def lank(namn, text=None):
    return f'<a class="internal-link" data-href="{e(namn)}" href="{e(namn)}">{e(text or namn)}</a>'


def kpi(i, etikett, tal, fot, ton=""):
    return (f'<div class="sb-card sb-kpi {ton}" style="--i:{i}"><div class="sb-label">{e(etikett)}</div>'
            f'<div class="sb-num" style="--to:{int(tal)}"></div><div class="sb-foot">{e(fot)}</div></div>')


def bygg(status, data):
    st = Counter(v.get("stage", "Byggd") for v in status.values())
    skickade = [s for s, v in status.items() if v.get("skickat")]
    positiva = st["Svar"] + st["Kund"]
    ringda = sum(1 for v in status.values() if (v.get("elliot") or {}).get("ringd"))
    ja_mejl = sum(1 for v in status.values() if v.get("skickat") and v.get("stage") in ("Svar", "Kund"))
    svarsfrekvens = str(round(100 * ja_mejl / len(skickade), 1)).replace(".", ",") if skickade else "0"

    # Ring i dag: svar, öppnat (notering), ring_igen till och med i dag
    ring = []
    for s, v in status.items():
        if v.get("stage") in ("Nej tack", "Kund", "Väntar", "Referens", "Avförd"):
            continue
        el = v.get("elliot") or {}
        ri = el.get("ring_igen")
        due = False
        if ri:
            try:
                due = datetime.date.fromisoformat(str(ri)[:10]) <= IDAG
            except ValueError:
                due = True
        if v.get("stage") == "Svar" or due or (v.get("notering") and "ring" in v.get("notering", "").lower()):
            d = data.get(s, {})
            prio = 0 if v.get("stage") == "Svar" else (1 if due else 2)
            ring.append((prio, -((d.get("status") or {}).get("kopsignal") or 0), s, d, v))
    ring.sort()

    # Sidor som tas ned inom 7 dagar
    ned = []
    for s, v in status.items():
        if v.get("sidan_ned") and v.get("stage") == "Mejl skickat":
            try:
                dag = datetime.date.fromisoformat(v["sidan_ned"])
            except ValueError:
                continue
            if 0 <= (dag - IDAG).days <= 7:
                ned.append((dag, s))
    ned.sort()

    # Mejl per dag (senaste 10 utskicksdagarna)
    per_dag = Counter(v["skickat"] for v in status.values() if v.get("skickat"))
    dagar = sorted(per_dag)[-10:]
    maxd = max([per_dag[d] for d in dagar] + [15])

    # Branscher
    br = Counter()
    for s, d in data.items():
        if status.get(s, {}).get("stage") in ("Referens",):
            continue
        br[{"stad": "Städ och flytt", "verkstad": "Verkstad och däck", "hantverk": "Hantverk och el",
            "salong": "Frisör och skönhet", "butik": "Butik", "kort": "Kortbutik"}.get(d.get("tema"), "Övrigt")] += 1
    total_br = sum(br.values()) or 1

    H = ["---", "tags: [dashboard, hubb]", "cssclasses: [sb-dashboard]", "---", "",
         '<div class="sb-dash">',
         '<div class="sb-orb sb-orb-a"></div><div class="sb-orb sb-orb-b"></div><div class="sb-orb sb-orb-c"></div>',
         '<div class="sb-floor"></div>',
         '<header class="sb-head">',
         '<div class="sb-head-text"><div class="sb-eyebrow"><span class="sb-live"></span>SveBlush · hjärnan</div>',
         '<h1 class="sb-title">Dashboard</h1>',
         f'<div class="sb-sub">Uppdaterad {NU.day} {MAN[NU.month-1]} {NU:%H:%M} · leads ur repot, synkas hit varje morgon 07:43 · {lank("Hjärnan", "öppna hjärnan")}</div>',
         '</div>' + CORE + '</header>']
    K = ['<section class="sb-grid sb-kpis">',
         kpi(0, "Leads", len(status) - st["Referens"], "i databasen"),
         kpi(1, "Mejlade", len(skickade), "av leadsen i databasen"),
         kpi(2, "Positiva svar", positiva, f"{svarsfrekvens} % av de mejlade sa ja", "sb-good"),
         kpi(3, "Kunder", st["Kund"], "betalande", "sb-good"),
         kpi(4, "Samtal loggade", ringda, "fältet ringd i Obsidian", "sb-warn" if ringda == 0 else ""),
         kpi(5, "Sidor ned 7 d", len(ned), "ring innan de försvinner", "sb-warn" if ned else ""),
         "</section>"]

    T, M, I, S = [], [], [], []
    # Tratt
    steg = [("Byggd", len(status) - st["Referens"]), ("Mejl skickat", len(skickade)),
            ("Svar", positiva), ("Kund", st["Kund"])]
    top = max(steg[0][1], 1)
    T += ['<section class="sb-grid sb-two">', '<div class="sb-card sb-wide" style="--i:6"><div class="sb-card-title">Tratten</div>']
    for j, (namn, n) in enumerate(steg):
        pct = max(2, round(100 * n / top))
        T.append(f'<div class="sb-row"><div class="sb-row-l">{lank("Läge – " + namn, namn) if namn != "Byggd" else e(namn)}</div>'
                 f'<div class="sb-track"><div class="sb-bar" style="--w:{pct}%;--d:{j}"></div></div><div class="sb-row-r">{n}</div></div>')
    def pr(a, b):
        return (str(round(100 * a / b, 1)).replace(".", ",") + " %") if b else "–"
    T.append('<div class="sb-conv">'
             f'<div><b>{pr(len(skickade), steg[0][1])}</b><span>byggda som mejlats</span></div>'
             f'<div><b>{pr(ja_mejl, len(skickade))}</b><span>mejlade som sagt ja</span></div>'
             f'<div><b>{pr(st["Kund"], max(positiva, 1))}</b><span>ja som blivit kund</span></div></div>')
    T.append("</div>")
    # Branscher (donut + lista)
    acc, stops = 0, []
    farger = ["#7c9cff", "#b18cff", "#53e0c7", "#ffb86b", "#ff7ab6", "#9aa4b2", "#ffd36b"]
    for j, (namn, n) in enumerate(br.most_common()):
        a = acc * 100 / total_br; acc += n; b = acc * 100 / total_br
        stops.append(f"{farger[j % len(farger)]} {a:.2f}% {b:.2f}%")
    T += ['<div class="sb-card" style="--i:7"><div class="sb-card-title">Branscher</div><div class="sb-donut-wrap">',
          f'<div class="sb-donut-stage"><div class="sb-donut-tilt"><div class="sb-donut" style="background:conic-gradient({", ".join(stops)})"></div></div><div class="sb-donut-label"><span>{total_br}</span><small>leads</small></div></div>',
          '<ul class="sb-legend">']
    for j, (namn, n) in enumerate(br.most_common()):
        T.append(f'<li><i style="background:{farger[j % len(farger)]}"></i>{lank("Bransch – " + namn, namn)}<b>{n}</b></li>')
    T += ["</ul></div></div>", "</section>"]

    # Mejl per dag
    M += ['<section class="sb-grid"><div class="sb-card sb-wide" style="--i:8"><div class="sb-card-title">Förstamejl per utskicksdag <span class="sb-muted">tak 15</span></div><div class="sb-cols">']
    for j, d in enumerate(dagar):
        n = per_dag[d]
        h = max(4, round(100 * n / maxd))
        dd = datetime.date.fromisoformat(d)
        M.append(f'<div class="sb-col"><div class="sb-col-n">{n}</div><div class="sb-col-bar" style="--h:{h}%;--d:{j}"></div><div class="sb-col-l">{dd.day}/{dd.month}</div></div>')
    M += ["</div></div></section>"]

    # Ring i dag + nedtagning
    I += ['<section class="sb-grid sb-two">', '<div class="sb-card" style="--i:9"><div class="sb-card-title">Ring i dag</div><ul class="sb-list">']
    if not ring:
        I.append('<li class="sb-muted">Inget i kön just nu.</li>')
    for _, _, s, d, v in ring[:8]:
        tel = d.get("telefon") or ""
        tag = {"Svar": "svarat"}.get(v.get("stage"), "öppnat / ring igen")
        I.append(f'<li><div>{lank(s, d.get("namn") or s)}<span class="sb-pill">{e(tag)}</span><div class="sb-muted">{e(d.get("stad"))} · {e(v.get("notering") or "")[:90]}</div></div>'
                 f'<a class="sb-tel" href="tel:{e(tel.replace(" ", ""))}">{e(tel)}</a></li>')
    I += ["</ul></div>", '<div class="sb-card" style="--i:10"><div class="sb-card-title">Sidan tas ned snart</div><ul class="sb-list">']
    if not ned:
        I.append('<li class="sb-muted">Inga nedtagningar närmaste 7 dagarna.</li>')
    for dag, s in ned[:8]:
        d = data.get(s, {})
        I.append(f'<li><div>{lank(s, d.get("namn") or s)}<div class="sb-muted">{e(d.get("stad"))} · {e(d.get("telefon"))}</div></div><span class="sb-date">{dag.day}/{dag.month}</span></li>')
    I += ["</ul></div>", "</section>"]

    # Agenter + DAC
    S += ['<section class="sb-grid sb-two">', '<div class="sb-card" style="--i:11"><div class="sb-card-title">Agenterna</div><ul class="sb-list sb-agents">']
    for namn, nar in AGENTER:
        S.append(f'<li><div><span class="sb-dot"></span>{lank(namn)}</div><span class="sb-muted">{e(nar)}</span></li>')
    S += ["</ul></div>", '<div class="sb-card" style="--i:12"><div class="sb-card-title">Snabbvägar</div><ul class="sb-list">',
          f'<li><div>{lank("Leads.base", "Leaddatabasen")}</div><span class="sb-muted">Ring i dag · Alla · Tratt</span></li>',
          f'<li><div>{lank("Agentutveckling")}</div><span class="sb-muted">söndagar</span></li>',
          f'<li><div>{lank("Start här")}</div><span class="sb-muted">regler och priser</span></li>',
          f'<li><div>{lank("Day After Court")}</div><span class="sb-muted">YouTube-kanalen</span></li>',
          "</ul></div>", "</section>"]
    S += ['<footer class="sb-foot-note">Belopp visas aldrig här (repot är publikt). Siffror räknas ur leads.json.</footer>', "</div>", "",
          "![[Day After Court#Läget]]", ""]

    def sek(nr, namn, rad):
        return [f'<div class="sb-section" style="--i:{nr}"><span class="sb-sec-nr">{nr:02d}</span><span class="sb-sec-namn">{namn}</span><span class="sb-sec-rad">{rad}</span></div>']
    t = H + sek(1, "Översikt", "läget just nu") + K + sek(2, "I dag", "det som ger pengar närmast") + I \
        + sek(3, "Tratt och marknad", "var leadsen finns och hur långt de kommit") + T \
        + sek(4, "Utskick", "förstamejl per dag, tak 15") + M + sek(5, "Systemet", "agenterna och genvägar") + S
    open(OUT, "w", encoding="utf-8").write("\n".join(t))


def main(status=None):
    if status is None:
        status = json.load(open(os.path.join(ROOT, "_verktyg/leads.json"), encoding="utf-8"))
    data = {}
    for f in glob.glob(os.path.join(ROOT, "_foretag/*/data.json")):
        data[f.split(os.sep)[-2]] = json.load(open(f, encoding="utf-8"))
    bygg(status, data)


if __name__ == "__main__":
    main()
