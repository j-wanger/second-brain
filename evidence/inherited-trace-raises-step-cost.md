---
name: An inherited raw trace made each step dearer; dropping it added steps
kind: finding
attached_to:
  - {to: share-full-traces-between-agents, as: mixed}
  - {to: keep-loaded-context-small, as: evidence+}
---
After a mid-run model switch, a raw inherited trajectory made each strong-model step cost more through long context, with step count about the same; dropping the trajectory on downshift made the weak model take more steps, rebuilding context.

## Sources
- notes/items/arxiv-org-abs-2608-24358.md: Sec. 4.3 mechanism analysis

## History
- 2026-11-16 b59: created from The Handoff Tax
- 2026-11-19 b169: moved from keep-loaded-context-small to share-full-traces-between-agents (consolidation): inherited vs dropped trajectory on model switch: dropping cost steps, inheriting cost per step
- 2026-11-19 f-b169: verifier b169 (log 22766): restored to keep-loaded-context-small (evidence+), kept on share-full-traces-between-agents (mixed): a carried trajectory is resent every step, the accumulated-history cost that idea's scope keeps
