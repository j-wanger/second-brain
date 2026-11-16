---
name: Triage each survivor with fixed checks and allow unresolved
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Triage each surviving mutant with five checks: type context, reachability, downstream use, semantic comparison, and an attempt to build a distinguishing input. Label it equivalent, testing gap, or unresolved with the missing evidence named.

## Sources
- notes/items/gh-trailofbits-skills-tree-main-plugins-mutation-testing.md: mutation-testing skill, equivalent-mutants reference; unmeasured

## History
- 2026-11-16 b29: created from the Trail of Bits mutation-testing skill
