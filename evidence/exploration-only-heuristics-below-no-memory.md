---
name: Lessons from exploration alone scored below no memory; validated solver lessons scored highest
status: dropped
kind: finding
attached_to:
  - {to: verbal-reflection-on-failure, as: evidence+}
---
In a cumulative AppWorld ablation, heuristics from exploration alone scored 35.7 mean success against 44.3 with no memory; drawing them from solver attempts added 15.8, and keeping each only after three straight successes added 4.5, reaching 59.0.

## Sources
- sources/repos/illuin-tech__daedalus.md: blog tables.ts ablation rows A to D; one generation run per row, five inference runs

## History
- 2026-11-17 b132: created from the DAEDALUS repository
- 2026-11-18 f-b132: dropped (verifier b132, log 18240): a rival node for the DAEDALUS ablation solver-traces-drive-heuristics already holds from the same repository; its numbers and Sources line moved there
