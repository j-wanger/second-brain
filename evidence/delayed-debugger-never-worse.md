---
name: A debugger unlocked after five rewrites was never worse than none
kind: finding
attached_to:
  - {to: tool-exposure-timing, as: evidence+}
  - {to: memory-timing-schedule, as: evidence+}
---
Unlocking the debugger only after the fifth rewrite was at least as good as the no-debugger agent in every SWE-bench Lite cell, while giving it from step one sometimes hurt.

## Sources
- notes/items/arxiv-org-abs-2503-21557.md: debug-gym, 3 runs per setting, no significance test

## History
- 2026-11-17 b74: created from debug-gym
- 2026-11-17 f-b74: verifier b74 (log 11368): also attached to memory-timing-schedule, the general schedule idea; statement unchanged
