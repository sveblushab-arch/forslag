---
tags: [hubb, lage]
---
# Läge: Referens

2 leads. Agenten som flyttar leads hit: [[Veckoanalys]]. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'stage == "Referens"'
views:
  - type: table
    name: Leads
    order: [file.name, ort, telefon, kopsignal, skickat, sidan_ned, utfall]
```
