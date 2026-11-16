---
name: Count an agreement as kept through compaction only by next actions
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Score each agreement twice after compaction: is it present in the summary, and did the agent's next actions (its tool calls) keep it? Only the second counts as held.

## Sources
- notes/items/arxiv-org-abs-2604-28031.md: proposed by the note for a compaction search (unmeasured)

## History
- 2026-11-16 b12: created from DriftBench
