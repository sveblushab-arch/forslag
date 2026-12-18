---
tags: [hubb, bransch]
---
# Bransch: Frisör och skönhet

13 leads. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'bransch_namn == "Frisör och skönhet"'
views:
  - type: table
    name: Leads
    order: [file.name, stage, ort, telefon, kopsignal, skickat, utfall]
```
