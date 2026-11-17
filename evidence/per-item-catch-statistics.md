---
name: Audit items with three per-item counts instead of a fitted model
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Per item, compute over archived runs the pass or catch rate, the rate a fixed trivial baseline achieves, and the point-biserial correlation with each examinee's total. Never caught suggests a dead item; caught by the baseline adds no signal.

## Sources

- notes/items/arxiv-org-abs-2505-15055.md: the note's deterministic adaptation of PSN-IRT, inferred and untested; rates are noise below about 20 runs
- notes/items/gh-allenai-fluid-benchmarking.md: flag items caught in 0% or 100% of archived runs as saturated, to retire or replace (proposed)
- notes/items/gh-felipemaiapolo-tinybenchmarks.md: per-bug catch rate and point-biserial discrimination across the archive would show dead-weight bugs; an item every variant or no variant catches tells nothing between variants (proposed)
- notes/items/arxiv-org-abs-2402-14992.md: catch rate and correlation with total catches per planted bug; caught by nobody may be unfair, by everyone carries no signal, negative discrimination needs a human look (proposed)
- notes/items/arxiv-org-abs-2509-11106.md: Fluid Benchmarking note: an item passed by all or none carries no signal, and one whose catch correlates negatively with total catches is suspect; point-biserial, not a fitted 2PL (inferred transfer, untested)
## History
- 2026-11-16 b26: created from PSN-IRT
- 2026-11-17 b78: Sources line from tinyBenchmarks
- 2026-11-17 b79: Sources line from Fluid Benchmarking
- 2026-11-17 b79: Sources line from the fluid-benchmarking repo
- 2026-11-17 b80: Sources line from the tinyBenchmarks repo
