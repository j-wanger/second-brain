---
name: Put a computed goal predicate in the stop hook
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Install the goal as a predicate in a Stop hook so unmet clauses send the agent back when it tries to stop; the predicate holds for every scenario, not an aggregate, and is computed, not model-judged.

## Sources
- notes/items/arxiv-org-abs-2611-03517.md: sec 2.2, one build-check-time command and banned libraries checked by binary symbols

## History
- 2026-11-16 b59: created from Ask, Don't Equip
