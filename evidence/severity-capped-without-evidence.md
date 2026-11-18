---
name: Cap a finding's severity unless it cites its evidence
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
A reviewer's high-severity finding of a contract break must cite the full signature, the declaration's file and line, and the contract text; without them code caps it at medium.

## Sources
- notes/items/gh-kyy-logs-code-review-gate-skill.md: references/output-schema.md
- sources/repos/kyy-logs__code-review-gate-skill.md: references/output-schema.md; with no textual contract, code invariants or tests may be cited, and not having read something does not count as its absence (unmeasured)

## History
- 2026-11-16 b37: created from code-review-gate-skill
- 2026-11-18 b136: Sources line added from the code-review-gate-skill repo study
