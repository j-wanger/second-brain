---
name: A named-set review pass raised catch rate on one regression
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: evidence+}
---
Adding a named-set generalization pass to an edge-case reviewer raised its catch rate from 50% to 100% on one real regression, at a 19% token cost per run. Runs, model and how catch rate was computed are not stated.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD CHANGELOG #2524; a changelog entry, single regression

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
