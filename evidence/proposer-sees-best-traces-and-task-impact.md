---
name: The proposer sees the current best's traces plus what each edit broke and fixed
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Each iteration the proposer gets the verbatim traces of only the candidate it builds on, never every rejected attempt, plus which tasks each prior edit broke and fixed and the passing set to protect.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: docs/ARCHITECTURE.md and core/cap_evolve/harness.py; unmeasured

## History
- 2026-11-18 b156: created from the cap-evolve repo study
