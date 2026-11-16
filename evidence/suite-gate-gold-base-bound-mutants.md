---
name: Admit a suite only if gold passes three fresh runs, base fails, and each bound mutant dies
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Admit a generated test suite only if it passes the reference in 3 fresh runs with identical outcomes, fails on the base, and kills each mutant in the scenario bound to that mutant's clause.

## Sources
- notes/items/arxiv-org-abs-2611-02440.md: Sec. 3.4 gate; revisions re-pass every earlier gate

## History
- 2026-11-16 b27: created from SessionFarmer
