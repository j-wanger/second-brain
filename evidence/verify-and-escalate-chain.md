---
name: Escalate only after cheap attempts apply but fail
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Try cheap models in a fixed order and stop at the first verified pass; escalate to the strongest model only when at least k=2 cheap attempts produced patches that apply but none resolved.

## Sources
- sources/repos/alphaXiv__agent-as-a-router-c4474ce1.md: constants.py OOD_CHEAP_CHAIN and ood_repro.py

## History
- 2026-11-17 b112: created from the agent-as-a-router repo study
