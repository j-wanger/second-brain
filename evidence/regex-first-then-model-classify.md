---
name: Classify by a title regex first, a small model only as fallback
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Label each pull request's task type by a regex for a Conventional Commits title prefix first; only when it fails, call a small model with a strict JSON schema giving reason, type and confidence.

## Sources
- notes/items/arxiv-org-abs-2602-09185.md: AIDev analysis/classify_pr.py with gpt-4.1-mini; dropped from v4 onward because the data grew too large to classify
- sources/repos/SAILResearch__AI_Teammates_in_SE3.md: classify_pr.py; regex labels get confidence 10, bodies are cut to 10000 tokens, results checkpointed every 50; unmeasured

## History
- 2026-11-17 b79: created from the AIDev dataset paper
- 2026-11-17 b103: Sources line from the AI Teammates replication notebooks
