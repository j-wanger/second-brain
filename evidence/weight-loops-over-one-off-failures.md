---
name: Weight repeated error loops above one-off failures
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
When mining failed sessions for corrections, detect error loops and re-fetch loops (collapse command variants, count repeats) and weight them above one-off failures.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: loops.py; the correction writer is a model and its effect is unmeasured

## History
- 2026-11-16 b60: created from the Headroom repo study
