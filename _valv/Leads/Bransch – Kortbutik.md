---
tags: [hubb, bransch]
---
# Bransch: Kortbutik

3 leads. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'bransch_namn == "Kortbutik"'
views:
  - type: table
    name: Leads
    order: [file.name, stage, ort, telefon, kopsignal, skickat, utfall]
```
