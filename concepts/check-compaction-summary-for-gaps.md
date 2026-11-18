---
name: Check a compaction summary for what it lost before it replaces history
aliases: [compaction gap check, summary loss probe]
kind: principle
parent: null
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: compaction-carries-the-next-action, type: overlaps, why: "shared: a compaction summary can drop what the work needs; differs: that one says what the summary must hold, this one audits it for gaps before it replaces history"}
  - {to: agent-text-stands-alone, type: overlaps, why: "shared: a reader without the session tests text for what it silently depends on; differs: here the text replaces history for the same agent, there it is left in the code for later readers"}
status: dropped
demoted_to: check-compaction-summary-for-gaps
---
Before a compaction summary replaces the history, check it for what it lost: a reader without the history asks what the summary misses, and an agent that still holds the full context answers.

## Implementations
- sources/repos/harbor-framework__harbor.md: Terminus-2 compacts in three steps, summary, gap questions from a fresh-context subagent, answers from a full-context subagent (unmeasured)

## History
- 2026-11-17 f-b130: created (verifier b130, log 17953): the log's store_gap said no idea covers checking a compaction summary for what it lost, so the outcome is new; compaction-gap-questions moved here from persist-state-before-context-loss
- 2026-11-18 b143: refined with the pi-extensions repo study; statement unchanged
- 2026-11-18 f-b143: narumiruna__pi-extensions line moved to persist-state-before-context-loss (verifier b143, log 19392): the source gives no gap check by a history-less reader; its rules are about persisting state
- 2026-11-18 b151: overlaps relation to agent-text-stands-alone (mu repo study); statement unchanged
- 2026-11-18 c: demoted to technique check-compaction-summary-for-gaps on compaction-carries-the-next-action: It is a specific procedure ('a reader without the history asks what the summary misses') for ensuring what compaction-carries-the-next-action requires a summary to hold ('the decision made and the next action'); one source.
