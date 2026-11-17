---
name: Log run length per result to check decay from existing data
kind: technique
attached_to:
  - {to: success-decays-with-horizon, as: technique}
---
Record turn count, tool-call count and malformed-action count with each result, so the outcome can be plotted against run length without a new experiment before paying for a horizon sweep.

## Sources
- notes/items/arxiv-org-abs-2609-01660.md: the note's plan; it runs a horizon sweep only if logged turn counts show success falling with turns

## History
- 2026-11-17 b77: created from the long-horizon degradation paper
