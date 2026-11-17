---
name: "Most scope-check flags came from the environment, not the agent"
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Of 11 scope-check flags in a gated agent workflow, six came from a cloud-sync client and two from verification or bytecode writes, not from the agent's changes.

## Sources
- notes/items/arxiv-org-abs-2611-05094.md: flag causes in the spec-driven workflow audit

## History
- 2026-11-16 b62: created, from arXiv 2611.05094
