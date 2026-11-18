---
name: Cap a finding's severity unless it cites its evidence
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
A reviewer's high-severity finding of a contract break must cite the full signature, the declaration's file and line, and the contract text; without them code caps it at medium.

## Sources
- notes/items/gh-kyy-logs-code-review-gate-skill.md: references/output-schema.md

## History
- 2026-11-16 b37: created from code-review-gate-skill
- 2026-11-18 b136: Sources line added from the code-review-gate-skill repo study
- 2026-11-18 f-b136: kyy-logs__code-review-gate-skill line removed (verifier b136, log 18732): the b37 note line already cites output-schema.md
