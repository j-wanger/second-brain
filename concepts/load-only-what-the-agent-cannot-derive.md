---
status: dropped
dropped_why: "verifier b73 (log 11204): note-what-the-record-lacks and keep-loaded-context-small already state it"
name: An instruction file pays only for what the agent cannot derive
aliases: [underivable rules only]
kind: principle
parent: keep-loaded-context-small
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: unknown-gaps-need-always-loaded-pointers, type: overlaps, why: "shared: loaded text gains only where the agent cannot close the gap itself; differs: that one is stale training knowledge, this one is facts the repo does or does not show"}
---
Applied to instruction files: expect gains only from what the agent cannot derive from the repo, such as a convention the code does not show. Facts it can find by reading at most save turns.

## Implementations
- notes/items/gh-antoga-agents-contract.md: the author's reading of a 5-run A/B; candidate context should carry information the agent cannot recover by reading (the note's filter, inferred)

## History
- 2026-11-17 b73: created from the agents-contract repo study as a child of keep-loaded-context-small (adds: which loaded content can pay)
- 2026-11-17 f-b73: dropped (verifier b73, log 11204): a rival of note-what-the-record-lacks, which was not checked; its source line and finding moved there
