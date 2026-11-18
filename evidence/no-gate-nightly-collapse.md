---
name: Without a validation gate, nightly skill learning collapsed
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
  - {to: regularize-search-moves, as: evidence+}
---
With a weak target and single-sample reflection, nightly skill learning without a validation gate fell from 0.554 to 0.026 over 5 nights; with the gate every edit was rejected and the score held at 0.570.

## Sources
- sources/repos/microsoft__SkillOpt.md: docs/sleep/RESULTS.md stress case; single seed (42), 10 tasks per night, an experiment recipe rather than the default

## History
- 2026-11-18 b141: created from the SkillOpt repo study
