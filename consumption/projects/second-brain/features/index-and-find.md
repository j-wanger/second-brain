---
type: feature
name: "Generated index and candidate search"
project: second-brain
status: built
implemented_in: ["scripts/index.py", "scripts/find.py", "INDEX.md"]
governed_by:
  - {concept: small-always-loaded-layer, status: met, how: "INDEX.md holds hubs, the idea tree and pointers; content is read on demand.", check: "./sb measure (INDEX words)"}
  - {concept: precompute-before-the-question, status: met, how: "The index is built before the batch runs.", check: "./sb index"}
  - {concept: hybrid-retrieval, status: partial, how: "Keyword (BM25) only; no embedding or shared-source signal.", check: "none"}
---
Code writes a small map of the store and a keyword search ranks candidates, so the agent reads few files.

## Gaps
- hybrid-retrieval: Keyword (BM25) only; no embedding or shared-source signal.

## History
- 2026-11-16 s2: created from the process audit
