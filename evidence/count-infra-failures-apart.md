---
name: Count infrastructure failures apart from scored runs
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Keep infrastructure failures (disconnects, no record) out of the scoring denominator and report their count separately; mixing them in can fake a condition effect.

## Sources
- notes/items/arxiv-org-abs-2607-17937.md: only 29 of 57 extension attempts were scoreable; the Irrelevant cell was 5 scoreable of 25
- notes/items/arxiv-org-abs-2604-03081.md: rate-limit, timeout and API-error runs get their own labels, not counted as refusals; some cells were 61-65% errors
- sources/repos/alibaba__aacr-bench.md: missing results counted in missing_instances and excluded from denominators; a StopFailure hook logs retry-exhausted runs to their own file
- sources/repos/rsi-gear__gear.md: an infrastructure failure is never recorded as reward 0, and a discarded or unpromoted candidate is not negative experience; design doc, unmeasured

## History
- 2026-11-16 b59: created from the context-rot white-box study
- 2026-11-16 b67: Sources line from PoisonedSkills
- 2026-11-17 b112: Sources line from the aacr-bench repo study
- 2026-11-18 b153: Sources line from the Gear repo study; statement unchanged
