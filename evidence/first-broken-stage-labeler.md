---
name: Label each memory failure by its first broken stage with code
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
A deterministic script labels each failing memory pairing with its first broken stage (coverage miss, ranking miss, form degradation, use failure), using shared files or identifiers as anchors.

## Sources
- notes/items/arxiv-org-abs-2609-23570.md: sec. 4.4; two LLM judges auditing it agreed weakly on fine labels (kappa 0.24-0.35)

## History
- 2026-11-16 b18: created from VibeMemBench
