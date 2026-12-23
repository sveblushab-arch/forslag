---
tags: [hubb, lage]
---
# Läge: Klar att skicka

3 leads. Agenten som flyttar leads hit: [[Daglig körning (Del A)]]. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'stage == "Klar att skicka"'
views:
  - type: table
    name: Leads
    order: [file.name, ort, telefon, kopsignal, skickat, sidan_ned, utfall]
```
