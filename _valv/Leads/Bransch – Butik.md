---
tags: [hubb, bransch]
---
# Bransch: Butik

2 leads. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'bransch_namn == "Butik"'
views:
  - type: table
    name: Leads
    order: [file.name, stage, ort, telefon, kopsignal, skickat, utfall]
```
