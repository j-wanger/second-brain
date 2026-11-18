---
name: Cheaper models in review roles let planted defects ship
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
Cheaper review roles failed on one project: with the same sonnet reviewers, a planted defect shipped in 4/5 runs under a sonnet controller, caught 5/5 under opus; forced-haiku task reviewers flagged 0 of 10 planted defects at correct severity.

## Sources
- sources/repos/obra__superpowers.md: docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md; N=5 runs per gate on one project, deterministic defect check

## History
- 2026-11-18 b145: created from the superpowers repo study
- 2026-11-18 f-b145: evidence- on small-model-for-narrow-helpers removed (review is a judging role, not a narrow helper, as f-b65 ruled); statement now says the 4/5 against 5/5 contrast changed only the controller tier, the reviewers being sonnet in both (verifier b145, log 19527)
