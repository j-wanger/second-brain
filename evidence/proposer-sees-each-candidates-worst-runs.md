---
name: Show the proposer every candidate's failed and lowest-scoring runs first
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Build the proposer's context from every candidate in turn, each giving its failed runs then its lowest scores first, cap one run's excerpt at 4000 characters, and never let the model under test propose its own harness.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/meta_harness/method.py (unmeasured)

## History
- 2026-11-17 b95: created from the Reef repo study
