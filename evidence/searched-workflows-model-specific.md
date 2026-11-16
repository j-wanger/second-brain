---
name: Workflows searched with one model scored lower on another
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
Workflows found by search with one executor model scored lower when run with a different executor, so a searched workflow is specific to the model it was found with.

## Sources
- notes/items/arxiv-org-abs-2410-10762.md: AFlow paper; no figure given in the note
- conflicts with: harness-gains-transfer-across-models

## History
- 2026-11-16 b29: created from AFlow
