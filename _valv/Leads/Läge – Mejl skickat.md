---
tags: [hubb, lage]
---
# Läge: Mejl skickat

56 leads. Agenten som flyttar leads hit: [[Utskick (Del B)]]. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'stage == "Mejl skickat"'
views:
  - type: table
    name: Leads
    order: [file.name, ort, telefon, kopsignal, skickat, sidan_ned, utfall]
```
