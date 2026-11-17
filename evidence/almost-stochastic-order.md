---
name: Compare seed distributions with Almost Stochastic Order
aliases: [ASO, eps_min]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
To compare two systems' scores across several random seeds without assuming a distribution, compute Almost Stochastic Order's eps_min, an upper confidence bound on the violation ratio; treat eps_min < 0.2 as A better and report the number.

## Sources
- notes/items/gh-kaleidophon-deep-significance.md: deepsig's aso(); the note says the threshold is a judgment call, not a p-value, and suits continuous aggregates, not paired binary per-item outcomes
- sources/repos/Kaleidophon__deep-significance.md: deepsig/aso.py, 1000 bootstrap iterations at confidence 0.95; the README recommends eps_min < 0.2 over 0.5, citing higher Type I error in the authors' paper

## History
- 2026-11-16 b22: created from deep-significance
- 2026-11-17 b97: Sources line from the deep-significance repo study
