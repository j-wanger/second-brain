---
name: Selective retrieval matched always retrieving and was faster
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
A model retrieving 75% of the time scored 69.97 edit similarity against 69.95 always retrieving; threshold selection sped completion 27-28%, greedy selection 61-69% at about one point lost, and as a policy for other models it cut latency about 25%.

## Sources
- notes/items/arxiv-org-abs-2403-10059.md: Tables 3-5; thresholds chosen on the evaluation tasks themselves, so somewhat optimistic

## History
- 2026-11-16 b58: created from Repoformer (selective retrieval for code completion)
