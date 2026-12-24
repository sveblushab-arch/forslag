"""Skriver in att en påminnelse har skickats (24 dec 2026).

Kör direkt efter att påminnelserna gått, före leads_valv.py och git push:
  python3 _verktyg/paminnelse.py p1 2026-12-28 slug1 slug2 ...
  python3 _verktyg/paminnelse.py p2 2026-12-28 slug1 ...

Sätter fältet p1 eller p2 i _verktyg/leads.json. Ett datum som redan står där skrivs inte över.
Okänd slug = fel och inget sparas, så att en felstavning inte försvinner tyst.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATUS = os.path.join(ROOT, "_verktyg/leads.json")


def main(argv):
    if len(argv) < 3 or argv[0] not in ("p1", "p2") or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", argv[1]):
        sys.exit(__doc__)
    falt, datum, slugs = argv[0], argv[1], argv[2:]
    status = json.load(open(STATUS, encoding="utf-8"))
    okanda = [s for s in slugs if s not in status]
    if okanda:
        sys.exit("Okända slugs, inget sparat: " + ", ".join(okanda))
    for s in slugs:
        if status[s].get(falt):
            print(f"{s}: {falt} fanns redan ({status[s][falt]}), orört")
        else:
            status[s][falt] = datum
            print(f"{s}: {falt} = {datum}")
    json.dump(status, open(STATUS, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
