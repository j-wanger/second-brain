---
name: Agent reviewers wrote fewer, more precise comments than a retrieval pipeline
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
On one code review benchmark, a coding agent as reviewer had recall 10.1% and precision 39.9%; a model with embedding retrieval had recall 47.2% and precision 6.7%. Agents wrote far fewer comments.

## Sources
- notes/items/gh-alibaba-aacr-bench.md: paper Table 3; ground truth incomplete, so precision reads low; no human agreement reported for the matching judge

## History
- 2026-11-16 b36: created from AACR-Bench
