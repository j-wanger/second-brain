---
name: Propose from several parents and mini-batches in parallel each step
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Each step, sample several parents from the frontier and several mini-batches per parent, run all reflection calls concurrently, screen each child on its mini-batch, then fully validate accepted children in parallel.

## Sources
- notes/items/arxiv-org-abs-2610-36774.md: Section 2, src/gepa/strategies/proposal_sampling.py PxNSampling; parent sampling and child selection are separate knobs

## History
- 2026-11-16 b27: created from the batched GEPA paper
