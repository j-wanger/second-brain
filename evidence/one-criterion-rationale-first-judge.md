---
name: One criterion per judge, rationale before verdict
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Give each model judge exactly one criterion, have it write its rationale before the verdict through field order and prompt, and prefer pass/fail verdicts, keeping numeric scales for criteria that are truly graded.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: score.py system prompt and website/concepts/judges.md
- sources/repos/hamelsmu__evals-skills.md: skills/write-judge-prompt/SKILL.md; one failure mode per binary judge, critique before verdict, severity as several binary judges

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
- 2026-11-17 b130: Sources line from the evals-skills repo study
