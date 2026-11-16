---
name: Each grading defense blocked only its own hacking route
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: freeze-memory-before-scoring, as: evidence+}
---
A scripted attacker won by evaluator tampering and by test-data leakage in every unlocked episode; locking the evaluator or denying test reads each blocked only its own route, both together blocked both. Evaluator locking cost 25-31% median runtime.

## Sources
- notes/items/arxiv-org-abs-2603-11337.md: RewardHackingAgents Table I; the regime code is not in the public repo

## History
- 2026-11-16 b17: created from RewardHackingAgents
