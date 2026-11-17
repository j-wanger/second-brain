---
name: An outcome label defaults to unknown without an evidence line
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Label each failed run or PR as agent fault, non-agent fault or unknown; unresolved annotator disagreement goes to unknown, and unknown is the default when no evidence line backs a fault label.

## Sources
- notes/items/arxiv-org-abs-2605-22534.md: the paper's code book (disagreement to unknown); the evidence-line default is the note's rule for its own ledger

## History
- 2026-11-16 b66: created from the agent-PR merge and rejection study
