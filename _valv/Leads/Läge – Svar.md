---
tags: [hubb, lage]
---
# Läge: Svar

4 leads. Agenten som flyttar leads hit: [[Inkorg]]. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'stage == "Svar"'
views:
  - type: table
    name: Leads
    order: [file.name, ort, telefon, kopsignal, skickat, sidan_ned, utfall]
```
