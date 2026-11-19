---
name: About half of 60 text benchmarks no longer separated their top models
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
  - {to: plan-benchmark-retirement, as: evidence+}
---
Of 60 text benchmarks, 29 were high or very high on a saturation index (the top-1 to top-5 gap within noise), and 14 very high.

## Sources
- notes/items/arxiv-org-abs-2602-16763.md: observational study of 60 benchmarks from one coalition, annotated by 23 researchers

## History
- 2026-11-17 b76: created from the benchmark saturation study
- 2026-11-19 b168: attached to plan-benchmark-retirement as evidence+ (promotion pass): about half the benchmarks no longer separated their top models, so sets wear out
