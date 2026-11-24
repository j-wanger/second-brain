---
name: A curated, terse tool surface cut tokens and raised correct verdicts
kind: finding
attached_to:
  - {to: consolidate-tools-by-task, as: evidence+}
---
Cutting a verification server's advertised tools from 48 to a curated 12 with terse definitions moved a gpt-4o agent from 129,882 tokens and 2/5 correct verdicts to 54,930 tokens and 5/5; no detection capability changed.

## Sources
- sources/repos/reticlehq__reticle.md: bench/agent-loop-and-replay.md; 5 scenarios, one model, at most 14 turns, single runs noisy (±1 verdict); marked a historical record; with the 12 tools fixed, description variants alone ran 69,956, 54,930 and 46,540 tokens at 4, 5 and 4 of 5

## History
- 2026-11-18 b152: created from the Reticle repo study
- 2026-11-23 b179: Reticle Sources line extended with the description-only arms from note item 36 (measurement lens); statement unchanged
