---
name: "A rule-based review-plan classifier matched 26 of 46 blind labels"
kind: finding
attached_to:
  - {to: match-compute-to-difficulty, as: evidence-}
---
A rule-based classifier choosing a change's review plan matched 26 of 46 frozen blind labels; 6 answers were lighter kinds than expected, and a guard that lightens only verified prose or manifests meant 0 of those ran a lighter plan.

## Sources
- sources/repos/saphan-ai__proven.md: Proven scout-intent blind v1 REPORT.md; one run, nothing tuned, 7 frozen labels disputed, no model ran, placeholder file contents; whether lighter plans keep the same findings is unmeasured

## History
- 2026-11-18 b154: created from the Proven repo study; a limit on estimating difficulty per task, which the guard made safe rather than accurate
