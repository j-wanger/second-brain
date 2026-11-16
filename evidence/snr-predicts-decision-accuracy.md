---
name: Signal-to-noise, not signal or noise alone, predicted ranking agreement
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
Signal alone and noise alone barely predicted whether small-scale model rankings held at large scale; their ratio did (R = 0.79). Noise also correlated with scaling-law error (R = 0.65).

## Sources
- notes/items/arxiv-org-abs-2508-13144.md: Signal and Noise, OLMES tasks, pretraining checkpoints; noise over the last checkpoints tracked seed and data-order noise (R squared 0.82 and 0.86), a proxy that does not apply to agent runs

## History
- 2026-11-16 b16: created from Signal and Noise
