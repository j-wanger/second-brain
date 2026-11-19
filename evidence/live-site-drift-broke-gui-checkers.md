---
name: Live website changes broke 13 of 46 checkers in one benchmark section
kind: finding
attached_to:
  - {to: pin-live-answers-in-time, as: evidence+}
  - {to: remeasure-checker-on-change, as: evidence+}
---
In one GUI benchmark's 46 browser tasks, live website changes broke the evaluators of 13. Fixing them moved one submission from 24/46 to 37/46 in that section and from 42.5% to 46% overall.

## Sources
- sources/repos/uiuc-kang-lab__agentic-benchmarks.md: benchmarks/osworld/README.md; one submission (UI-TARS) inspected by hand, chrome section only; the authors call the patches temporary since websites keep changing

## History
- 2026-11-18 b161: created from the agentic-benchmarks repo note
- 2026-11-18 f-b161: renamed (verifier b161, log 21402): 13 of 46 is 28%, not a third; statement and attachment unchanged
- 2026-11-19 b168: attached to remeasure-checker-on-change as evidence+ (promotion pass): checkers broke as their inputs changed after they were built
