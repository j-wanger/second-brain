---
name: Memory cannot encode a step no stored run succeeded at
kind: finding
attached_to:
  - {to: induce-routines-from-successes, as: evidence-}
---
A memory built from successes could not encode a step no stored trajectory succeeded at: the pool held 61/300 successes, about 12% of rollouts examined the key object, and the key operation appeared 0 times in the memory.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: alfworld examine analyses; gpt-5.4-mini, examine rate from 40 sampled rollouts

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
