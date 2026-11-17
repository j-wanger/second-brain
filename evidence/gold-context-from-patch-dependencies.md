---
name: Build gold context by tracing out from the gold patch, checked for sufficiency
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
For each task, trace dependencies out from the gold patch to the code regions a fix needs, and count that context sufficient if a model given only it produces a passing patch in one of five tries.

## Sources
- notes/items/arxiv-org-abs-2602-05892.md: ContextBench, experts at about 40 minutes per task; the gold set is not claimed minimal, and sufficiency depends on the model used

## History
- 2026-11-17 b80: created from ContextBench
