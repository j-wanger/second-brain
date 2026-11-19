---
name: Audit items with three per-item counts instead of a fitted model
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Per item over archived runs: pass or catch rate, fixed trivial baseline's rate, point-biserial correlation with total. Never caught suggests a dead item; baseline-caught adds no signal.

## Sources
- notes/items/arxiv-org-abs-2505-15055.md: the note's deterministic adaptation of PSN-IRT, inferred and untested; rates are noise below about 20 runs
- notes/items/gh-allenai-fluid-benchmarking.md: flag items caught in 0% or 100% of archived runs as saturated, to retire or replace (proposed)
- notes/items/gh-felipemaiapolo-tinybenchmarks.md: per-bug catch rate and point-biserial discrimination across the archive would show dead-weight bugs; an item every variant or no variant catches tells nothing between variants (proposed)
- notes/items/arxiv-org-abs-2402-14992.md: catch rate and correlation with total catches per planted bug; caught by nobody may be unfair, by everyone carries no signal, negative discrimination needs a human look (proposed)
- notes/items/arxiv-org-abs-2509-11106.md: an item passed by all or none carries no signal; negative correlation with total catches is suspect; point-biserial, not fitted 2PL (inferred transfer, untested)

## History
- 2026-11-16 b26: created from PSN-IRT
- 2026-11-17 b78: Sources line from tinyBenchmarks
- 2026-11-17 b79: Sources line from Fluid Benchmarking
- 2026-11-17 b79: Sources line from the fluid-benchmarking repo
- 2026-11-17 b80: Sources line from the tinyBenchmarks repo
- 2026-11-17 m-b79: over the body cap after the union merge of lanes b79 and b80: statement trimmed (same three counts) and the Fluid Benchmarking gloss shortened, wording only; no source dropped
- 2026-11-17 f-m-b79: statement restores 'pass or catch rate' and 'fixed' (verifier m-b79, log 12645); the shortened Fluid Benchmarking Sources line could not be restored here, since its earlier wording is not in the working tree
- 2026-11-19 b169: moved from check-the-scoring-instrument to judge-eval-by-signal-to-noise (consolidation): per-item catch and baseline rates find dead and non-discriminating items to drop, raising an eval's signal to noise
