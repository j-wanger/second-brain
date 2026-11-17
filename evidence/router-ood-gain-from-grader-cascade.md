---
name: A router's reported gain came from grader-selected best-of-N
kind: finding
attached_to:
  - {to: coverage-then-selection, as: evidence+}
---
A router's out-of-distribution 62.50 against 57.14 for always-Opus came, in the released code, from a fixed cascade stopping at the first model the grading tests resolved: best-of-up-to-five with the grader selecting, despite a no-oracle claim.

## Sources
- notes/items/arxiv-org-abs-2606-22902.md: ood_repro.py verify_and_escalate; inferred by the note from reading the code, not run; the gain is about 9 of 176 tasks

## History
- 2026-11-17 b81: created from the Agent-as-a-Router paper (CodeRouterBench)
- 2026-11-17 f-b81: freeze-memory-before-scoring attachment removed (verifier b81, log 12306): no learned memory or helper is involved; the grader as selector is coverage-then-selection's case
