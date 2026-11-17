---
name: Report the miss rate on the rare class beside precision
kind: technique
attached_to:
  - {to: trivial-baseline-beside-skewed-scores, as: technique}
---
When one class dominates, report the share of rare-class cases the classifier misses beside its precision; high precision can hide that most rare cases are missed.

## Sources
- notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md: the note's advice after a 99%-precise flakiness classifier missed most real faults on one Chromium tester
- notes/items/arxiv-org-abs-2302-10594.md: the note's advice to report missed bugs and false failures separately, after a combined score rose while misses doubled

## History
- 2026-11-16 f-b20: created from the Chromium execution-failure flakiness paper (verifier b20, log 2390: a different remedy from printing the trivial answer's score)
- 2026-11-16 b65: Sources line from the arXiv version of the Chromium study
