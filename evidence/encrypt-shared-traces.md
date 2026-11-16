---
name: Encrypt published traces so answers do not enter training data
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
Encrypt agent traces before sharing them publicly, so they do not leak benchmark answers into future training data.

## Sources
- notes/items/arxiv-org-abs-2510-11977.md: Holistic Agent Leaderboard hal/utils/encryption.py before upload to Hugging Face

## History
- 2026-11-16 b16: created from the Holistic Agent Leaderboard
