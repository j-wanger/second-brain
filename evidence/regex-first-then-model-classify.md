---
name: Classify by a title regex first, a small model only as fallback
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Label each pull request's task type by a regex for a Conventional Commits title prefix first; only when it fails, call a small model with a strict JSON schema giving reason, type and confidence.

## Sources
- notes/items/arxiv-org-abs-2602-09185.md: AIDev analysis/classify_pr.py with gpt-4.1-mini; dropped from v4 onward because the data grew too large to classify

## History
- 2026-11-17 b79: created from the AIDev dataset paper
