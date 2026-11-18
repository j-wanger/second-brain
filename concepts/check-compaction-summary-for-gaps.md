---
name: Check a compaction summary for what it lost before it replaces history
aliases: [compaction gap check, summary loss probe]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: compaction-carries-the-next-action, type: overlaps, why: "shared: a compaction summary can drop what the work needs; differs: that one says what the summary must hold, this one audits it for gaps before it replaces history"}
---
Before a compaction summary replaces the history, check it for what it lost: a reader without the history asks what the summary misses, and an agent that still holds the full context answers.

## Implementations
- sources/repos/harbor-framework__harbor.md: Terminus-2 compacts in three steps, summary, gap questions from a fresh-context subagent, answers from a full-context subagent (unmeasured)
- sources/repos/narumiruna__pi-extensions.md: a compaction design note: persist the exact replacement history, rebuild policy context from current state, bound every retained channel, and do not infer losslessness from exact persistence (unmeasured)

## History
- 2026-11-17 f-b130: created (verifier b130, log 17953): the log's store_gap said no idea covers checking a compaction summary for what it lost, so the outcome is new; compaction-gap-questions moved here from persist-state-before-context-loss
- 2026-11-18 b143: refined with the pi-extensions repo study; statement unchanged
