---
name: Random test cuts of the same size lost about a quarter of kills
kind: finding
attached_to:
  - {to: selective-repair, as: evidence+}
---
Random subsets the size of requirement-preserving reductions lost a median 21.5-27.5% of mutant kills, up to 55.7%.

## Sources
- notes/items/doi-org-10-1145-2635868-2635921.md: FSE 2014, 18 Java projects; the random baseline beside coverage- and mutant-preserving greedy cuts

## History
- 2026-11-16 b35: created from the test-suite reduction trade-offs paper
