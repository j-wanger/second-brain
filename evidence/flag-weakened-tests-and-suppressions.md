---
name: Flag diffs that weaken tests or add suppressions
kind: technique
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: technique}
---
Deterministically flag a diff that removes, skips or focuses tests, lowers coverage thresholds, or adds ignore comments, as a cheap red flag on the change.

## Sources
- notes/items/gh-fallow-rs-fallow.md: the weakened-tests and added-suppression diff-risk rules (unmeasured)

## History
- 2026-11-16 b57: created from fallow
