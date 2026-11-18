---
name: Archive the transcript first; advance the watermark only after the batch settles
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Hooks at stop, session end and pre-compaction copy the full transcript into an append-only archive before distilling, and a per-session watermark advances only after a batch settles, so a missed hook costs latency, not data.

## Sources
- notes/items/gh-tigerless-labs-agent-memory.md: core/distill.py and core/watermark.py
- sources/repos/tigerless-labs__agent-memory.md: repo study: raw increments are archived at each boundary before distillation; rejected ops get repair rounds, leftovers queue as pending, then the watermark advances

## History
- 2026-11-16 b61: created from tigerless-labs/agent-memory
- 2026-11-18 b159: Sources line from the agent-memory repo study; statement unchanged
