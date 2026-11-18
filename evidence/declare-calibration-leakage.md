---
name: Each tuned method declares what data its settings saw
kind: technique
attached_to:
  - {to: thresholds-need-provenance, as: technique}
---
Give every tuned method a config block declaring whether its settings used ground truth, signal evaluation, diagnosis evaluation or review labels, so a threshold chosen on the scored data is visibly marked as such.

## Sources
- sources/repos/eyuansu62__LogDx.md: hybrid-grep-120k-rtk-tail-v3.json anti_leakage block, uses_diagnosis_eval true

## History
- 2026-11-17 b124: created from the LogDx repo study
