---
name: Violation after compaction tracked whether the rule survived the summary
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
When the rule survived the summary, violation was 0%; when it was dropped, 38%. Soft organisational policies decayed +50 points, hard safety norms +6.

## Sources
- notes/items/arxiv-org-abs-2606-22528.md: Sec. 5; survival judged by an LLM judge; one author

## History
- 2026-11-16 b65: created from the governance-decay (compaction) paper
