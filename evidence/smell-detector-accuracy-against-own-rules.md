---
name: "A smell detector's accuracy measured only its own rule definitions"
status: dropped
kind: finding
attached_to:
  - {to: search-on-denser-proxy, as: evidence+}
---
A test-smell detector reported precision 85-100%, recall 90-100% and mean F-score 96.5%, measured as agreement with its authors' own rule definitions, not whether a flagged smell harms bug detection.

## Sources
- notes/items/testsmells-org.md: site claim from the FSE 2020 tool paper

## History
- 2026-11-16 b58: created from the testsmells.org catalogue and tsDetect
- 2026-11-16 f-b58: dropped (verifier b58, log 8823): a detector agreeing with its own definitions says nothing for optimising a denser proxy; kept as a caution in the testsmells bound line on search-on-denser-proxy
