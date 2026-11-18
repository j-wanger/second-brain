---
name: A question hit rate hid a fall in fragment recall
kind: finding
attached_to:
  - {to: score-each-demand, as: evidence+}
---
Dropping only the short-fragment vectors kept the question hit rate at 96% while fragment recall fell from 93% to 73%, so the headline hit rate masked lost coverage.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: algorithm-effectiveness-report.md; same small corpus, no held-out set

## History
- 2026-11-18 b135: created from the KiroCrew repo study
