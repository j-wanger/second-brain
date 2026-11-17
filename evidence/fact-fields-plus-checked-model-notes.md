---
name: Handoff notes split into code-derived facts and checked model fields
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Take handoff facts (changed files, last validation command and outcome) from the event log and git; the model fills the rest in strict JSON, writes UNKNOWN without evidence, claims no unobserved pass, and is retried if it contradicts git.

## Sources
- notes/items/arxiv-org-abs-2606-02875.md: Handoff Debt structured_notes.py and structured_summarizer.py; outcome found by string markers, crude

## History
- 2026-11-16 b51: created from Handoff Debt
