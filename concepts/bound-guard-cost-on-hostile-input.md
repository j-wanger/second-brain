---
name: A guard bounds its own cost on input an attacker shapes
aliases: [adversarial scan cost, pin the worst-case cost in a test]
kind: principle
parent: guard-fails-closed
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: approximate-toward-the-cheap-error, type: overlaps, why: "shared: a guard is built so its limits err on the safe side; differs: this one is the guard's own running cost, which crafted input can drive"}
---
Applied to a guard's own work on input an attacker can shape: bound its cost, with scans linear in input length, and pin the worst case in a test, since crafted input can stall the guard.

## Implementations
- sources/repos/FailproofAI__failproofai.md: secret patterns are compiled into a linear scan form for the model-input redactor, and the test file pins the cost so a pattern that reintroduces the blow-up fails in tests, not production

## History
- 2026-11-17 b93: created from the failproofai repo study; child of guard-fails-closed, which covers a guard that cannot compute its check but not one whose computation the attacker can make slow
