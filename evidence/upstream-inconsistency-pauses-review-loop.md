---
name: A reviewer concern about an upstream decision pauses for the user
kind: technique
attached_to:
  - {to: review-checks-correctness-not-need, as: technique}
---
A reviewer concern tagged as contradicting, deviating from or leaving a gap in an earlier step's decision pauses the review loop for the user, since a downstream step never settles it alone.

## Sources
- sources/repos/nirecom__agents.md: skills/_shared/codex-review-loop.md and upstream-inconsistency-pause.md (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
- 2026-11-18 f-b144: statement cut to the upstream-inconsistency pause (verifier b144, log 19482): the 2-round review cap is already held from this repository on verdict-from-severity-counts-with-round-cap
