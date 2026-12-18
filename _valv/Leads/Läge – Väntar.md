---
tags: [hubb, lage]
---
# Läge: Väntar

1 leads. Agenten som flyttar leads hit: [[Daglig körning (Del A)]]. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'stage == "Väntar"'
views:
  - type: table
    name: Leads
    order: [file.name, ort, telefon, kopsignal, skickat, sidan_ned, utfall]
```
