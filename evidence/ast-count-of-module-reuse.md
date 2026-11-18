---
name: Count module reuse from syntax trees
kind: technique
attached_to:
  - {to: build-on-what-the-workspace-holds, as: technique}
---
Measure reuse deterministically: parse the code's syntax trees, call a file with several local imports an integration file, and count which public symbols of standalone modules the integration files import.

## Sources
- notes/items/arxiv-org-abs-2603-17104.md: DIR metric (evaluation/dir_metric.py), Python only; its import thresholds are arbitrary
- sources/repos/lunaryan__drift-benchmark.md: repo study of the same metric: integration files import at least 3 local modules (fallback 2); DIR is the share of reference public symbols integration code imports

## History
- 2026-11-16 b51: created from SLUMP
