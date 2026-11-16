---
name: The checker must be independent of the maker
aliases: [separate tester]
kind: principle
state: proposed
hubs:
  - {hub: agent-verification, edge: used_for, part: "who decides the output is correct", conditions: null, evidence: "Reflexion self-written tests: 16.3% false-pass on MBPP vs 1.4% HumanEval; MBPP result below baseline", cost: "a second agent or held-out tests"}
  - {hub: na-na, edge: applies_to, part: "independent tester feeds builder; track tester false-pass rate against holdout", conditions: null, evidence: "inferred in source", cost: null}
relations:
  - {to: self-correction-needs-external-signal, type: supports, why: "an external signal must also be independent to be trusted"}
---
Whoever decides that work is done should not be the one who made it. Measure the checker by how often it passes wrong work, the costliest error since it stops the loop early.

## Implementations
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion's same-model tests passed wrong code (false positives), ending retries with wrong answers

## History
- 2026-11-15 b1: created from Reflexion
