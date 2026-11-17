---
name: A code mediator allows, reuses or nudges repeated actions
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A deterministic mediator answers each action Allow, Reuse or Nudge: reuse only reads and searches under unchanged state, nudge edit-free test reruns and short loops, always allow setup and error-following, and cap interventions.

## Sources
- notes/items/arxiv-org-abs-2608-00808.md: section State-Conditioned Action Mediation; thresholds hand-chosen and unpublished; it allows on its own errors; the note infers reuse pointers dangle after compaction

## History
- 2026-11-16 b54: created from Ledger
