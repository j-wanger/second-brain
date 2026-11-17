---
name: Put the cache breakpoint on the last block of every step
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
In a multi-step agent, put the prompt-cache breakpoint on the last content block of every request so each step reuses the previous step's prefix; caching only the system prefix left 178M uncached input tokens in one eval.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: bench/backends/anthropic.py and the Sonnet 5 analysis; affects billing only

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
