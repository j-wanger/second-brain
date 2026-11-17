---
name: A benchmark's weighted score was a plain average in its code
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A benchmark paper defines its score as a gamma-weighted mean over rounds, but the shipped scorer computes only gamma=1, a plain average that rewards early speed as much as staying power.

## Sources
- notes/items/arxiv-org-abs-2603-03823.md: SWE-CI benchmark/summarize.py, metrics_func; code reading

## History
- 2026-11-16 b50: created from SWE-CI
