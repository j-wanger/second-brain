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

## History
- 2026-11-16 b32: created from agent-context-lab
- 2026-11-16 b42: conflicts line added: a constraints-preserving prompt kept under 40% of side rules on long histories
