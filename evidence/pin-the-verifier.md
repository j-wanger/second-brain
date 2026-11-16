---
name: Pin the verifier so changes come only from what it checks
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Fix the verifier's model, prompt, temperature and seed, and cache its verdicts by output hash, so any change across rounds comes from the checked model.

## Sources
- notes/items/arxiv-org-abs-2609-01345.md: section 4 wind-tunnel setup

## History
- 2026-11-16 b13: created from the cheap-verifier cascade paper
