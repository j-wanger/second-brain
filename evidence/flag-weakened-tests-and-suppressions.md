---
name: Flag diffs that weaken tests or add suppressions
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Deterministically flag a diff that removes, skips or focuses tests, lowers coverage thresholds, or adds ignore comments, as a cheap red flag on the change.

## Sources
- notes/items/gh-fallow-rs-fallow.md: the weakened-tests and added-suppression diff-risk rules (unmeasured)

## History
- 2026-11-16 b57: created from fallow
- 2026-11-16 f-b57: moved from green-steps-or-the-agent-cheats to independent-verifier beside flag-new-ci-relaxations (verifier b57, log 8672): a weakening detector does not realize a path of green steps, as f-b46 ruled
