---
name: An optimizer's proposer gets outcome labels, never gold
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Remove the answer key from every rollout workspace and send the proposer only per-judge outcome labels. Redact judge rationale by default, since a paraphrased gold answer defeats content matching; rationale marked gold-free is capped at 400 characters.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: agent_eval/optimize/redact.py

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
