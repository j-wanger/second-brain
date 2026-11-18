---
name: Weight repeated error loops above one-off failures
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
When mining failed sessions for corrections, detect error loops and re-fetch loops (collapse command variants, count repeats) and weight them above one-off failures.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: loops.py; the correction writer is a model and its effect is unmeasured
- sources/repos/headroomlabs-ai__headroom.md: loops.py strips pagination and integers from command signatures, counts 3 or more repeats, and weights rules by wasted tokens

## History
- 2026-11-16 b60: created from the Headroom repo study
- 2026-11-17 b130: Sources line from the headroom repo study
