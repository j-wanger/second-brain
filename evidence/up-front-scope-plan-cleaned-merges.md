---
name: An up-front scope plan cleaned merges that a late warning did not
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
In a scripted simulation of parallel agents graded on a real git merge, clean integration went 1/9 with no coordination, 4/9 with a vague late warning and 9/9 with an up-front scope plan; conflicts fell from 13 to 0.

## Sources
- notes/items/arxiv-org-abs-2610-07261.md: NP-Bench Tier A, scripted toy scenarios; the plan arm differs in timing, specificity and merge order at once (authors' section 9)

## History
- 2026-11-17 b72: created from NP-Bench
- 2026-11-17 f-b72: verifier b72 (log 11102): statement says the result comes from a scripted simulation, not agents' work
