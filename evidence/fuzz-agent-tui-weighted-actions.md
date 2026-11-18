---
name: Fuzz an agent's terminal UI with weighted random actions
kind: technique
attached_to:
  - {to: check-properties-over-the-trace, as: technique}
---
Fuzz a coding agent's terminal UI: a state extractor detects the agent's working indicator, and the action generator weights a no-op at 1000 against 10 while it works, otherwise sending random text, control keys, submits, scrolls and resizes.

## Sources
- sources/repos/antithesishq__bombadil.md: examples/claude.ts; input still allowed while working, which usually means queued messages (unmeasured)

## History
- 2026-11-17 b114: created from the bombadil repo study
- 2026-11-17 f-b114: reattached from busy-agent-input-steered-or-queued to check-properties-over-the-trace (verifier b114, log 16106): the runner extracts state, checks properties and picks actions, the design that idea holds; the weighting mostly withholds input, not steer-or-queue
