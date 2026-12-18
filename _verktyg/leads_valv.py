"""Leaddatabasen (Elliots beslut 18 dec 2026: Obsidian ersätter Sveblush OS).

Källor:
  _foretag/<slug>/data.json  fakta om företaget (namn, ort, telefon, svagheter)
  _verktyg/leads.json        status som körningarna sätter (stage, skickat, p1, p2, svar, sidan_ned, notering)
  _valv/Leads/<slug>.md      Obsidian-anteckningen. Elliots fält (ringd, utfall, nasta_steg, ring_igen)
                             och avsnittet "## Mina anteckningar" skrivs ALDRIG över.

Kör:  python3 _verktyg/leads_valv.py   (efter varje körning, före git push)
Åt båda hållen: Elliots fält läses in i leads.json under "elliot", sedan skrivs alla .md om.
"""
import json, os, glob, re, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATUS = os.path.join(ROOT, "_verktyg/leads.json")
DIR = os.path.join(ROOT, "_valv/Leads")
ELLIOT = ["ringd", "utfall", "nasta_steg", "ring_igen"]
AGENT = ["stage", "skickat", "p1", "p2", "svar", "sidan_ned", "notering"]
ANTECKNING = "## Mina anteckningar"


def yq(v):
    if v is None or v == "":
        return ""
    if isinstance(v, (int, float)):
        return str(v)
    return json.dumps(str(v), ensure_ascii=False)


def read_md(path):
    if not os.path.exists(path):
        return {}, ""
    t = open(path, encoding="utf-8").read()
    fm, body = {}, t
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", t, re.S)
    if m:
        body = m.group(2)
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            v = v.strip()
            if v.startswith('"'):
                try:
                    v = json.loads(v)
                except Exception:
                    v = v.strip('"')
            fm[k.strip()] = v
    notes = ""
    if ANTECKNING in body:
        notes = body.split(ANTECKNING, 1)[1].strip("\n")
    return fm, notes


def main():
    status = json.load(open(STATUS, encoding="utf-8")) if os.path.exists(STATUS) else {}
    os.makedirs(DIR, exist_ok=True)
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "_foretag/*/data.json"))):
        slug = f.split(os.sep)[-2]
        d = json.load(open(f, encoding="utf-8"))
        st = d.get("status") or {}
        rec = status.setdefault(slug, {"stage": "Byggd"})
        path = os.path.join(DIR, slug + ".md")
        fm, notes = read_md(path)
        # Elliots fält: Obsidian vinner
        el = rec.setdefault("elliot", {})
        for k in ELLIOT:
            if fm.get(k):
                el[k] = fm[k]
        if notes.strip():
            el["anteckningar"] = notes.strip()
        mejl = d.get("mejl") or {}
        bs = d.get("befintligSajt") or {}
        live = os.path.isdir(os.path.join(ROOT, slug))
        brister = [s.get("brist") for s in (mejl.get("svagheter") or []) if s.get("brist")]
        props = {
            "namn": d.get("namn"), "stage": rec.get("stage"), "ort": d.get("stad"),
            "telefon": d.get("telefon"), "epost": mejl.get("till"), "bransch": d.get("tema"),
            "typ": d.get("typ"), "kopsignal": st.get("kopsignal"), "variant": st.get("variant"),
            "pris": "gamla (4 900/6 900)" if d.get("prisVersion") == "2026-11" else "nya (6 990/9 990)",
            "byggd": st.get("byggd"), "skickat": rec.get("skickat"), "p1": rec.get("p1"), "p2": rec.get("p2"),
            "svar": rec.get("svar"), "sidan_ned": rec.get("sidan_ned"),
            "forslag": f"https://forslag.sveblush.shop/{slug}/?intern=1" if live else "",
            "nuvarande_sajt": bs.get("url"), "notering": rec.get("notering"),
        }
        lines = ["---"] + [f"{k}: {yq(v)}" for k, v in props.items()]
        lines += [f"{k}: {yq(el.get(k))}" for k in ELLIOT]
        lines += ["tags: [lead]", "---", "",
                  f"# {d.get('namn')}", "",
                  "*Fälten ringd, utfall, nasta_steg och ring_igen samt Mina anteckningar är dina. Resten skrivs av agenterna.*", ""]
        if brister:
            lines += ["## Svagheter i mejlet"] + [f"- {b}" for b in brister] + [""]
        if st.get("signaler"):
            lines += ["## Köpsignal", st["signaler"], ""]
        lines += [ANTECKNING, el.get("anteckningar", ""), ""]
        open(path, "w", encoding="utf-8").write("\n".join(lines))
        n += 1
    json.dump(status, open(STATUS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{n} leadfiler i _valv/Leads ({datetime.date.today()})")


if __name__ == "__main__":
    main()
