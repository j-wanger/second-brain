---
name: Identical re-runs of a coding workflow varied by minutes and tool calls
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Identical prompts re-run took 44.4 to 57.1 minutes, and reviewer escape-hatch tool calls swung from 1.0 to 6.3 per review; across 8 same-design runs the worst draw still beat baseline, with typical savings about 20-25%.

## Sources
- sources/repos/obra__superpowers.md: docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md; one project; after this the authors report only ranges

## History
- 2026-11-18 b145: created from the superpowers repo study
