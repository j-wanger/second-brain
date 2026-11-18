---
name: Three reruns of one batch verifier agreed on three quarters of lines
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Three runs of one batch verifier on the same 133 ingest decisions gave the same verdict on 99 (0.744); pairwise kappa was 0.317, 0.745 and 0.289.

## Sources
- sources/runs/run-verifier-planted-b22.md: own run; three runs on one batch, not preregistered

## History
- 2026-11-18 b166: created from own run run-verifier-planted-b22
- 2026-11-18 f-b166: verifier b166 (log 22224): detached from rerun-one-checker-and-merge: the runs judged an unplanted store with no answer key, so disagreement shows noise, not that one run finds only part of what reruns find
