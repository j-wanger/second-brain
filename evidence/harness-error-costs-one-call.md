---
name: A harness error costs one call; consecutive errors stop the run
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Catch a measurement-harness error on one search call so it costs that call, not the run, and abort the run after three consecutive harness errors.

## Sources
- sources/repos/ccsnow127__TeSearch.md: search.py (unmeasured)

## History
- 2026-11-17 b118: created from the TeSearch repo
