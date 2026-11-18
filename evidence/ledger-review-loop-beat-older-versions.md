---
name: A ledger-based review loop beat older versions that still fixed the bug
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
A review-fix loop with a findings ledger, escalation and recorded pins scored median 1.00 on five cases against 0.00 to 0.71 for older versions, which still fixed the planted bug and added tests in 6/6 runs.

## Sources
- sources/repos/trailofbits__skills.md: plugins/code-improver/evals/README.md; sonnet judge, 3 runs/case/arm, on the earlier skill-improver v2; artifact graders score old arms 0.00 by construction, since they keep no record

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
