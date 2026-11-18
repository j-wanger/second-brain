---
name: Per-criterion runtime evidence beat an unconstrained browser-agent audit
kind: finding
attached_to:
  - {to: scope-model-reviewer-to-narrow-checks, as: evidence+}
---
Over 765 scored rows, per-criterion runtime evidence plus a model judge reached 45.6% exact five-way status accuracy against 3.3% for a naive browser-agent audit, which found 0 of 31 oracle failures and returned 94.5% incomplete.

## Sources
- sources/repos/gasper60ti__flow-a11y.md: README.md; 17 scored curated scenarios, only 31 oracle failures, live reruns not reproducible; the baseline is weak and the authors call the result insufficient for autonomous assessment

## History
- 2026-11-17 b126: created from the flow-a11y repo study
- 2026-11-17 f-b126: moved from grade-by-world-evidence to scope-model-reviewer-to-narrow-checks (verifier b126, log 17497): both arms observe the running site; the contrast is narrow per-criterion checks against an open audit
