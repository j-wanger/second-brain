---
name: Store each planted bug as a hashed diff
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Store each planted bug as a unified diff against the correct code, with a hash, in the run ledger, so bugs stay small, reviewable and reproducible, and a diff that fails to apply is a loud error.

## Sources
- notes/items/arxiv-org-abs-2606-29088.md: MegaBugFix emits line diffs; the ledger form is the note's proposal, worth it only if bugs are regenerated or audited often

## History
- 2026-11-17 b70: created from MegaBugFix
