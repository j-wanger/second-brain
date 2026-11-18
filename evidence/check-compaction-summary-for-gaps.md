---
name: "Check a compaction summary for what it lost before it replaces history"
kind: technique
attached_to:
  - {to: compaction-carries-the-next-action, as: technique}
---
Before a compaction summary replaces the history, check it for what it lost: a reader without the history asks what the summary misses, and an agent that still holds the full context answers.

## Sources
- sources/repos/harbor-framework__harbor.md: Terminus-2 compacts in three steps, summary, gap questions from a fresh-context subagent, answers from a full-context subagent (unmeasured)

## History
- 2026-11-18 c: demoted from idea check-compaction-summary-for-gaps: It is a specific procedure ('a reader without the history asks what the summary misses') for ensuring what compaction-carries-the-next-action requires a summary to hold ('the decision made and the next action'); one source.
