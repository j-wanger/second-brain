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

## History
- 2026-11-16 b59: created from the context-rot white-box study
- 2026-11-16 b67: Sources line from PoisonedSkills
