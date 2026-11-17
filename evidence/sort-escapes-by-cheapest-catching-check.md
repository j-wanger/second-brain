---
name: Sort escaped bugs by the cheapest check that would have caught them
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
For each bug that escaped, name the cheapest local check that would have caught it (unit, integration, running the product, replay, none), and add a fast check only for a class that shows up more than once.

## Sources
- notes/items/heal-dev-benchmark.md: Heal sorted 29 escaped bugs from 90 days this way; the add-only-when-repeated rule is the note's adaptation

## History
- 2026-11-16 b48: created from Heal's PR-reviewer benchmark
