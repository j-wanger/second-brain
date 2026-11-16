---
name: A model review's best run did not reproduce on a frozen setup
kind: finding
attached_to:
  - {to: report-repeat-success, as: evidence+}
---
With skill and diff frozen by hash, the best review run on one case did not reproduce; the protocol requires 2 hits in 3 runs before counting a catch.

## Sources
- notes/items/gh-kyy-logs-code-review-gate-skill.md: eval/regression-suite PROTOCOL.md and TARGET-STABILITY.json; one case reported

## History
- 2026-11-16 b37: created from code-review-gate-skill
- 2026-11-16 f-b37: causal 'so' replaced (verifier b37, log 5046): the source gives the protocol and the unreproduced run side by side, not one as the cause of the other
