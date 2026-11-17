---
name: Run consecutive read-only tool calls together, others alone in order
kind: technique
attached_to:
  - {to: concurrent-agents-conflict-through-reads, as: technique}
---
Batch consecutive calls to tools that are read-only and not exclusive to run at once; run every other call alone, in its original order.

## Sources
- sources/repos/HKUDS__nanobot.md: tools/base.py and tools/execution.py; unmeasured

## History
- 2026-11-17 b94: created from the nanobot repo note
