---
name: The same debugger hurt from the start and helped when unlocked later
kind: finding
attached_to:
  - {to: tool-exposure-timing, as: evidence+}
  - {to: memory-timing-schedule, as: evidence+}
---
On 10 hand-made debugger-friendly programs, Llama-3.3-70B dropped from 56.7 to 36.7 with pdb from the start, then rose to 66.7 with pdb unlocked after five rewrites. Results across models were mixed and noisy.

## Sources
- notes/items/arxiv-org-abs-2503-21557.md: debug-gym mini-nightmare set, 10 tasks

## History
- 2026-11-17 b74: created from debug-gym
- 2026-11-17 f-b74: verifier b74 (log 11368): also attached to memory-timing-schedule, the general schedule idea; statement unchanged
