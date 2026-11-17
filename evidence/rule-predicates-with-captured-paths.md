---
name: Rules as conjunctions of small predicates, with path captures reused
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Write each dependency rule as a conjunction of small predicates (paths, dependency type, circular), and reuse a regex capture group from the from-path in the to-path, so one rule says a folder may only import its own subfolder.

## Sources
- notes/items/gh-sverweij-dependency-cruiser.md: src/validate/match-dependency-rule.mjs (unmeasured)

## History
- 2026-11-16 b53: created from dependency-cruiser
