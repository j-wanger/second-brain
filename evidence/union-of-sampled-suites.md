---
name: The union of 25 sampled test suites caught far more than one
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
Sending one test-generation prompt 25 times, a single suite averaged 89.9% branch coverage and 70.4% mutation score; the union of all 25 reached 98.8% and 83.0%, with most of the gain within the first five suites.

## Sources
- notes/items/arxiv-org-abs-2610-14808.md: Sect. 5 and Fig. 6; white-box setting (the model sees the source), 45 TestGenEval files, one model
- conflicts with: pooled-model-suites-added-little

## History
- 2026-11-16 b56: created from Testuary
