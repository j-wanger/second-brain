---
name: Date a benchmark's saturation from its submission history
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Order a benchmark's models by submission date; at each point compute the saturation index over the top 5 of all models submitted so far, and take time-to-saturation as the first date the index reaches 0.7.

## Sources
- sources/repos/evaleval__benchmark-saturation.md: temporal_saturation_metric.py; 0.7 is the floor of the "high" bin, where models are largely indistinguishable

## History
- 2026-11-17 b124: created from the benchmark-saturation repo study
