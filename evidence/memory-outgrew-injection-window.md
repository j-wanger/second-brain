---
name: Memory outgrew its injection window and learned facts went unseen
kind: finding
attached_to:
  - {to: evaluate-memory-over-time, as: evidence+}
---
When a memory outgrew a fixed 8000-character injection window, the store kept learning but usable knowledge froze: at 2.2 times the window, 172 learned facts were evicted against 133 visible.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: agentmem capacity notes; synthetic PropWorld, ground-truth-fed, Qwen3.6-27B; an interleaved schedule kept the store below the window

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
