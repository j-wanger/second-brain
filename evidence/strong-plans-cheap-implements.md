---
name: A strong model proposes strategies; a cheap model writes the trials
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
A strong model proposes several strategies in one call, each saying what to change, why and what limits to respect; a cheap model writes one trial per strategy, and trials are ranked by score.

## Sources
- notes/items/arxiv-org-abs-2610-03675.md: sec. 2.2; part of the gain may be that strong-only runs exhausted the budget
- sources/repos/chchenhui__frugalevo.md: repo controller.py: the guide returns a prose plan plus one reference implementation; k independent cheap calls each write one candidate, evaluated concurrently; two_tier false is the single-tier ablation

## History
- 2026-11-16 b18: created from FrugalEvo
- 2026-11-17 b118: Sources line from the FrugalEvo repo; statement unchanged
