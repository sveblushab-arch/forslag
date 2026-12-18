---
tags: [hubb, lage]
---
# Läge: Besök

1 leads. Agenten som flyttar leads hit: [[Dagens lista och ringpass]]. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'stage == "Besök"'
views:
  - type: table
    name: Leads
    order: [file.name, ort, telefon, kopsignal, skickat, sidan_ned, utfall]
```
