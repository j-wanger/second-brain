---
name: The working agent writes the compaction summary, not a separate model call
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
In the later consolidation pass, the tool exports old records with full content for the working agent to summarize and then accepts the agent's summary, so no separate model call or API key is needed.

## Sources
- sources/repos/gastownhall__beads.md: cmd/bd/compact.go, bd compact --analyze then --apply with the agent's summary; recommended over the built-in model-summary path (unmeasured)

## History
- 2026-11-17 f-b127: created (verifier b127, missed beads item 5): the batch stored only the model-summary compaction path
