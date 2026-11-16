---
name: A flaky-build detector beat its baselines, but log similarity got most of the way
status: dropped
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
On 10 projects, an SVM flaky-build detector reached F1 0.803 against 0.667 for a TF-IDF baseline; similarity to neighbouring logs alone reached 0.727, and committer trust ranked first by mutual information.

## Sources
- notes/items/arxiv-org-abs-2602-02307.md: 10 Java projects; counts disagree in the paper; no public code

## History
- 2026-11-16 b32: created from Flaky Builds in GitHub Actions
- 2026-11-16 f-b32: dropped (verifier b32, log 4312): a learned detector beating both simpler arms does not support preferring code, and its log-neighbour arm also uses an embedding model; at most neutral on deterministic-baseline-first, and no other idea's statement is tested by it
