---
name: A memory-writing model may only name handles it was shown
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Give the distilling model a sheet of existing memory handles and let each operation (new, supersede, update, skip) name only a handle from that sheet, so a steered model can at worst add a new file.

## Sources
- notes/items/gh-tigerless-labs-agent-memory.md: core/reconcile.py; rejected ops get bounded repair rounds, then a pending queue
- sources/repos/tigerless-labs__agent-memory.md: repo study: a handle is nameable for update or supersede only after the sheet or a tool result showed it, so steering can at most produce a new file (unmeasured)

## History
- 2026-11-16 b61: created from tigerless-labs/agent-memory
- 2026-11-18 b159: Sources line from the agent-memory repo study; statement unchanged
