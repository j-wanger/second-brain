---
name: Encrypt published traces so answers do not enter training data
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
Encrypt agent traces before sharing them publicly, so they do not leak benchmark answers into future training data.

## Sources
- notes/items/arxiv-org-abs-2510-11977.md: Holistic Agent Leaderboard hal/utils/encryption.py before upload to Hugging Face
- notes/items/gh-princeton-pli-hal-harness.md: the repo study confirms hal/utils/encryption.py encrypts and zips each trace with a password before upload

## History
- 2026-11-16 b16: created from the Holistic Agent Leaderboard
- 2026-11-16 b69: attached a second HAL source (repo study)
- 2026-11-18 b149: Sources line from the HAL harness repo study
- 2026-11-18 f-b149: verifier b149 (log 19979): the HAL repo note already confirms the same encryption before upload; the earlier note on the same repository already holds this on the item, so one repository was cited twice; princeton-pli__hal-harness line removed; statement unchanged
