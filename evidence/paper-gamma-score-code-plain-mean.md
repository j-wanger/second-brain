---
name: A benchmark's weighted score was a plain average in its code
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A benchmark paper defines its score as a gamma-weighted mean over rounds, but the shipped scorer computes only gamma=1, a plain average that rewards early speed as much as staying power.

## Sources
- notes/items/arxiv-org-abs-2603-03823.md: SWE-CI benchmark/summarize.py, metrics_func; code reading
- notes/items/gh-skylenage-ai-swe-ci.md: summarize.py metrics_func normalizes gains by the remaining gap and losses by the starting pass count; key name EvoScore(γ=1)

## History
- 2026-11-16 b50: created from SWE-CI
- 2026-11-16 b53: Sources line from the SWE-CI repo
