---
name: Anchoring a model scorer on its last report cut variance but may hide change
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
A model readiness scorer cut its score variance from 7% to 0.6% by grounding each run on the previous report; that anchoring can also hide real change between runs.

## Sources
- notes/items/factory-ai-using-linters-to-direct-agents.md: Factory's Agent Readiness, a vendor report; the anchoring risk is the note's

## History
- 2026-11-16 b35: created from Factory's linters post
