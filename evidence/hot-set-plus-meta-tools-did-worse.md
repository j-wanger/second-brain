---
name: Adding discovery meta-tools to a static hot tool set lowered verdicts and raised tokens
kind: finding
attached_to:
  - {to: keep-frequent-tools-static, as: evidence-}
---
With gpt-4o in a plain chat loop, a 12-tool static set plus two on-demand meta-tools reached 3/5 correct verdicts at 61,836 tokens, against 5/5 at 54,930 for the 12 tools alone; the meta-tools drew extra exploring turns.

## Sources
- sources/repos/reticlehq__reticle.md: bench/agent-loop-and-replay.md; 5 scenarios, single runs, ±1 verdict noise, no discovery scaffolding in the client; the authors expect on-demand loading to do better in a client built for it

## History
- 2026-11-23 b179: created from Reticle note item 37 (measurement lens)
