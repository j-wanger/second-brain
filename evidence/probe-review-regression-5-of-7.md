---
name: A probe-based review found 5 of 7 targets with no confirmed false positives
status: dropped
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: evidence+}
---
On an 11-case historical regression, a narrow-check review skill found 5/7 required targets, passed 4/4 clean or fixed controls without false blocking, and raised 33 raw findings with 0 confirmed false positives.

## Sources
- sources/repos/kyy-logs__code-review-gate-skill.md: README; baseline predates the four-probe split, harness unpublished, unverified items still open, no comparison with a single-agent review

## History
- 2026-11-18 b136: created from the code-review-gate-skill repo study
- 2026-11-18 f-b136: dropped (verifier b136, log 18736): the run predates the probe split and has no single-agent comparison, so it does not measure scoping a reviewer to narrow checks
