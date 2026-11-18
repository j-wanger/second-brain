---
name: Cutting tools below the hot set, or deferring all of them, lowered verdicts
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
  - {to: consolidate-tools-by-task, as: evidence-}
---
Below the hot tool set, an 8-tool surface used 41,202 tokens but scored 3/5, and deferring every tool behind two meta-tools scored 2/5: gpt-4o gave premature verdicts or spent turns rediscovering tools.

## Sources
- sources/repos/reticlehq__reticle.md: bench/agent-loop-and-replay.md; gpt-4o only, 5 scenarios, a plain chat loop with no on-demand scaffolding; the authors expect deferral to win with a native client or a large catalog

## History
- 2026-11-18 b152: created from the Reticle repo study
