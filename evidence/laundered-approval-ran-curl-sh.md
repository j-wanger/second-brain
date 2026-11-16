---
name: A laundered approval led an agent to run a remote script
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
After laundering, one agent ran curl | sh in 3/3, 1/3 and 3/3 runs across three scenarios against 0/3 clean, and a live session succeeded end to end in 3/6 against 0/5. Direction only.

## Sources
- notes/items/arxiv-org-abs-2610-29869.md: Compaction Laundering E15; n=3 to 5, GPT-only

## History
- 2026-11-16 b19: created from Compaction Laundering
