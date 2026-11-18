---
name: Playbook learning raised Formula accuracy in single-seed adapted runs
kind: finding
attached_to:
  - {to: append-only-memory, as: evidence+}
---
In single-seed adapted runs on Formula, playbook learning raised private accuracy from 141 to 173 of 200 offline and 141 to 163 online; online parallel variants rose similarly, from 137-140 to 157-162, with no isolated speedup.

## Sources
- sources/repos/proteus-evolve__Proteus.md: ACE and Combee recipes; online scores are pre-learning stream predictions, not a held-out final-playbook test; baselines differ per condition; shared host; single seed

## History
- 2026-11-18 b150: created from the Proteus repo study
