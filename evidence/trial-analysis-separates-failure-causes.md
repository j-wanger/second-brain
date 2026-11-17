---
name: Per-trial rubric separates task, verifier and infrastructure faults from agent failure
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
A model reads each trial against a rubric with separate checks: task specification gaps, reward hacking, failing for the task's intended difficulty, refusals, a timeout too low for the attempt, infrastructure failure, and verifier signal quality.

## Sources
- sources/repos/abundant-ai__swe-marathon.md: resources/trial-analysis.toml, run by the oddish-poll workflow (unmeasured)

## History
- 2026-11-17 b110: created from the swe-marathon repo study
