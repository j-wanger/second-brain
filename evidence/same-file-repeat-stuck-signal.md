---
name: Count repeated views of one file as a stuck signal
aliases: [same-file re-read counter]
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Count repeated views or edits of the same file in a run's transcript; past a threshold, treat the run as stuck and trigger an outside event, such as feedback or a stop.

## Sources
- notes/items/arxiv-org-abs-2604-22750.md: proposed by the note's author from the paper's observation that expensive runs repeat same-file views and edits; not tested as a trigger

## History
- 2026-11-16 b9: created from the agent token consumption paper
