---
name: A guard replay labelled by the guard's own matcher proves only plumbing
kind: finding
attached_to:
  - {to: label-independent-of-compared-systems, as: evidence+}
---
A guard's replay test picked its must-block set with the same matcher the hook runs and excluded every matched call from its must-pass set, so blocking all 22 and none of 400 showed plumbing, not that the rule was right.

## Sources
- notes/items/gh-ryanalberts-best-of-agent-harnesses-tree-main-skills-rules-to-guards.md: replay and matches in rules_guard.py, read in code; rightness rests on a person reading three examples per rule

## History
- 2026-11-16 b47: created from the rules-to-guards study
