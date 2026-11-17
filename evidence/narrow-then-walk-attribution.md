---
name: Pick the failing agent from the whole log, then walk only its turns
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
To find where a long failed run went wrong, judge the whole log once to pick the agent or phase, then check that slice step by step in order, stopping at the first step that derails the run.

## Sources
- notes/items/arxiv-org-abs-2505-00212.md: Who&When hybrid, best on step accuracy at about 149k tokens (Table 3)

## History
- 2026-11-17 b76: created from Who&When
