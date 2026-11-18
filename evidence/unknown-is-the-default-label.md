---
name: An outcome label defaults to unknown without an evidence line
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Label each failed run or PR as agent fault, non-agent fault or unknown; unresolved annotator disagreement goes to unknown, and unknown is the default when no evidence line backs a fault label.

## Sources
- notes/items/arxiv-org-abs-2605-22534.md: the paper's code book (disagreement to unknown); the evidence-line default is the note's rule for its own ledger
- sources/repos/cn-eveer__Agentic-PRs-Analysis.md: README coding rules: unknown is its own category, and a PR without coder consensus is labelled unknown

## History
- 2026-11-16 b66: created from the agent-PR merge and rejection study
- 2026-11-17 b119: Sources line from the Agentic-PRs-Analysis replication package; statement unchanged
