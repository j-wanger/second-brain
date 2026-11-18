---
name: Append a provenance record to a learned rule on every change
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
On every add, update, tag or soft-remove, append to the rule a record of its origin (trace id, epoch, learning text); clear its embedding on any content change, keeping embeddings in a disposable cache beside the diffable store.

## Sources
- sources/repos/kayba-ai__agentic-context-engine.md: ace/core/skillbook.py and SKILLBOOK_V2_PLAN.md (unmeasured)

## History
- 2026-11-17 b134: created from the Agentic Context Engine repo study
