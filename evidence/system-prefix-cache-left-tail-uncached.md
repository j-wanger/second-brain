---
name: Caching only the system prefix left the growing conversation uncached
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
In one multi-step agent eval, caching only the system prefix left 178M uncached input tokens; adding a breakpoint on the last block of each request cut uncached input to 1-2 tokens per step.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: bench/backends/anthropic.py and the Sonnet 5 analysis; affects billing only

## History
- 2026-11-17 f-b92: created (verifier b92, log 13655): the measured effect of rolling-cache-breakpoint, moved out of the technique's statement
