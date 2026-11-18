---
name: Everything that reacts to context fullness reads one measure
aliases: [shared fullness measure, truncation and compaction disagree]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: persist-state-before-context-loss, type: supports, why: "a compaction that never fires because its own measure under-counts gives the agent no point at which to save state"}
---
Every mechanism that reacts to context fullness, such as tool-output truncation and compaction, reads one shared measure. Measured separately they disagree: tool output gets cut while compaction never fires, and the agent stalls.

## Implementations
- sources/repos/eous__turnstone-memory.md: after truncation and compaction read different fullness estimates, a dead zone left the model with truncated output and no compaction for about 20 turns; the memory records one shared measure as the durable rule

## History
- 2026-11-17 b123: created from the turnstone-memory repo study; no idea covered two context mechanisms reading different fullness measures
