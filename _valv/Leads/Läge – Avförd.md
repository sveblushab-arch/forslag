---
tags: [hubb, lage]
---
# Läge: Avförd

1 leads. Agenten som flyttar leads hit: [[Inkorg]]. Del av [[Hjärnan]].

```base
filters:
  and:
    - 'file.hasTag("lead")'
    - 'stage == "Avförd"'
views:
  - type: table
    name: Leads
    order: [file.name, ort, telefon, kopsignal, skickat, sidan_ned, utfall]
```
