---
name: Mutating only the fix's files made most mutants reachable by its tests
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
Restricting mutation to files the reference fix touched, guided by the fail-to-pass test trace, raised the share of mutants that trip a fail-to-pass test from 15% to 69%.

## Sources
- notes/items/arxiv-org-abs-2605-22175.md: SWE-Mutation sec 3.1.2, App. D.1

## History
- 2026-11-16 b26: created from SWE-Mutation
