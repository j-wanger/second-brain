---
name: Default compaction dropped constraint text in most cases
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Default compaction kept a task's exact constraint phrase in 3 of 39 cases; a summary prompt told to keep each constraint verbatim kept 30 of 36 and 27 of 30.

## Sources
- notes/items/gh-qin-sor-agent-context-lab.md: agent-context-lab JSONL, denominators recounted by the note; exact-phrase probe counts a paraphrase as a loss; the task prompt was folded into the summary and a pinned-rules control is unrun; small samples, one provider
- conflicts with: prompt-fixes-kept-under-40-percent
- sources/repos/Qin-sor__agent-context-lab.md: README table, 8% and 15% default against 83% and 90% with the constraint-keeping prompt at flat token cost; the probe counts only exact phrases in non-tool messages

## History
- 2026-11-16 b32: created from agent-context-lab
- 2026-11-16 b42: conflicts line added: a constraints-preserving prompt kept under 40% of side rules on long histories
- 2026-11-17 b102: Sources line from the agent-context-lab repo note (sources/repos path)
