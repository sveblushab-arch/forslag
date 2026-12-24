---
tags: [hubb, lage]
---
# Läge: Nej tack

59 leads. Agenten som flyttar leads hit: [[Inkorg]]. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'stage == "Nej tack"'
views:
  - type: table
    name: Leads
    order: [file.name, ort, telefon, kopsignal, skickat, sidan_ned, utfall]
```
