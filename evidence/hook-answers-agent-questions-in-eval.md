---
name: A hook answers the agent's questions in a headless eval
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
In headless evals, a pre-tool hook plays the user: it answers the agent's questions from a per-case override, else a small model given the case files, else the first option with a warning.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: skills/eval-run/scripts/tools.py

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
- 2026-11-17 f-b126: moved from guard-fails-closed to ask-before-acting-when-ambiguous beside the other question-eval techniques; the observed crash pass-through moved to the finding crashing-hook-disabled-interception (verifier b126, log 17429)
