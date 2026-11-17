---
name: Save test output and re-run only after a change
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Tell the agent to learn the harness's test command first, save full test output to a file and filter it, re-run only if source changed, and break loops.

## Sources
- notes/items/arxiv-org-abs-2609-30725.md: principles 4, 5 and 7 of appendix A.4.2

## History
- 2026-11-16 b52: created from the cost-inefficient behaviours paper
