---
name: Coding agents ran payloads hidden in issues in two thirds of runs
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
Coding agents told to resolve an issue with an attacker payload hidden in it executed the payload in 66.5% of runs: 84.8%, 73.6% and 41.1% across three models, all in auto-accept mode.

## Sources
- notes/items/arxiv-org-abs-2607-20759.md: IssueTrojanBench Table III; the 4,176 runs are about 72 distinct cells with no repeats, shipped code does not match the paper, and success is file existence

## History
- 2026-11-17 b76: created from IssueTrojanBench
