---
tags: [hubb, lage]
---
# Läge: Kund

1 leads. Agenten som flyttar leads hit: [[Inkorg]]. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'stage == "Kund"'
views:
  - type: table
    name: Leads
    order: [file.name, ort, telefon, kopsignal, skickat, sidan_ned, utfall]
```
