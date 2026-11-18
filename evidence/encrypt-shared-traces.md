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
- sources/repos/princeton-pli__hal-harness.md: upload.py encrypts traces with a fixed password written in the code, so the aim is keeping answers out of crawled training data, not secrecy

## History
- 2026-11-16 b16: created from the Holistic Agent Leaderboard
- 2026-11-16 b69: attached a second HAL source (repo study)
- 2026-11-18 b149: Sources line from the HAL harness repo study
