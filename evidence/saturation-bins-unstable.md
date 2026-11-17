---
status: dropped
dropped_why: "verifier b76 (log 11721): bin instability of a meta-index says nothing on whether an eval can rank options; recorded on benchmark-saturation-index's Sources line"
name: Saturation ranks held under parameter changes but bins did not
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
Changing the saturation index's parameters kept benchmark ranks stable (Spearman 0.88-0.92), but only 18-48% of benchmarks stayed in the same bin, so binned labels are fragile where the continuous score is not.

## Sources
- notes/items/arxiv-org-abs-2602-16763.md: Table 1, sensitivity to k and alpha

## History
- 2026-11-17 b76: created from the benchmark saturation study
- 2026-11-17 f-b76: dropped (verifier b76, log 11721): evidence+ on judge-eval-by-signal-to-noise removed; the instability moved to the benchmark-saturation-index Sources line
