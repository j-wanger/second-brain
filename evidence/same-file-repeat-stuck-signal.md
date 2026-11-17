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
- notes/items/arxiv-org-abs-2609-02783.md: the note proposes a stall event (a repeated edit, or a failure count flat for k steps) to trigger showing tester feedback to a builder; untested

## History
- 2026-11-16 b9: created from the agent token consumption paper
- 2026-11-17 b77: Sources line from EarlyEval
