---
name: Asking the agent to trim its own patch was the weakest method
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Asked to remove unneeded edits from its own patch, the agent removed only 2-13% of lines, and 3.8-44.9% of attempts reintroduced the bug, touched wrong files or grew the patch; a code search removed 17.9-32.9%.

## Sources
- notes/items/arxiv-org-abs-2607-18161.md: TRIM Table III

## History
- 2026-11-16 b13: created from TRIM
