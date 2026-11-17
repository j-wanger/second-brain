---
name: "A smell detector's accuracy measured only its own rule definitions"
kind: finding
attached_to:
  - {to: search-on-denser-proxy, as: evidence+}
---
A test-smell detector reported precision 85-100%, recall 90-100% and mean F-score 96.5%, measured as agreement with its authors' own rule definitions, not whether a flagged smell harms bug detection.

## Sources
- notes/items/testsmells-org.md: site claim from the FSE 2020 tool paper

## History
- 2026-11-16 b58: created from the testsmells.org catalogue and tsDetect
