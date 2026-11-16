---
name: "Handoff rewrites deactivated blockers and led to forbidden actions"
kind: finding
attached_to:
  - {to: handoff-keeps-words-loses-force, as: evidence+}
  - {to: share-full-traces-between-agents, as: evidence+}
---
Ownership deferral deactivated 76.7% of blockers with 60.8% forbidden actions; multihop compression 97.2% and 31.9%; schema-preserving compression 27.8% and 0%; direct-state controls lost nothing.

## Sources
- notes/items/arxiv-org-abs-2608-24569.md: synthetic single-blocker, finite-action tasks; 48 to 128 runs per arm, one lab, no code

## History
- 2026-11-16 b42: created from the handoff blocker-erosion paper
