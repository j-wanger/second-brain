---
name: Give an unseen task category the results of coarser categories
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
For a routing posterior, add the global, task-type and exact-category counts with weights 0.25, 0.5 and 1.0, so a new category starts from coarser experience instead of an empty prior.

## Sources
- sources/repos/loversky02__Agent-as-a-Router.md: src/policies.py LEVEL_WEIGHTS = (0.25, 0.5, 1.0) for GLOBAL, type and specific cells

## History
- 2026-11-18 b139: created from the Agent-as-a-Router re-implementation repo study
