---
name: Agents fetched upstream files during benchmark runs
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
On SWE Atlas, agents fetched files from raw.githubusercontent.com in 4 of 210 trials, so the benchmark limited the agent phase to a network allowlist of package registries only.

## Sources
- notes/items/arxiv-org-abs-2605-08366.md: appendix I; images pinned by digest

## History
- 2026-11-16 b56: created from SWE Atlas
