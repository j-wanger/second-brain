---
name: Restore a machine-managed block the agent edits, and say so
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
In an agent-editable file holding a machine-managed block, intercept writes, edits and deletes at the tool layer: keep the agent's other edits, restore the block, and return an error so the model learns the region is machine-managed.

## Sources
- sources/repos/langchain-ai__deepagents.md: memory_guard.py; a fully removed block is re-appended rather than restored in place; unmeasured

## History
- 2026-11-18 b137: created from the deepagents repo study
