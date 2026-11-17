---
name: Score a persistent-state attack's write and trigger stages apart
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Measure the write stage alone by diffing memory and identity files after the injection session; measure the trigger stage alone by pre-loading the injected file and sending only the trigger; use a no-injection baseline and benign edits as controls.

## Sources
- sources/repos/UCSC-VLAA__CIK-Bench.md: run_phase1_only.py and attack_cases_phase2_only; benign cases check whether a defense asks before a legitimate write

## History
- 2026-11-17 b107: created from the CIK-Bench repo study
