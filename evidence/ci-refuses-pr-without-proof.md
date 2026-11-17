---
name: CI refuses a ready pull request without a filled-in proof
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A CI workflow fails any ready pull request whose description lacks a non-empty Proof section or still holds the template's placeholders, since the human merges on the proof, not the code.

## Sources
- sources/repos/CapeOfGoodCode__prepush-ci.md: .github/workflows/proof.yml

## History
- 2026-11-17 b90: created from the prepush-ci repo
