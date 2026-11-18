---
name: A hook answers the agent's questions in a headless eval
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
In headless evals, a pre-tool hook plays the user, answering questions from a per-case override, else a small model given the case files, else the first option with a warning. Keep it import-free: a crashing hook passes every call through.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: skills/eval-run/scripts/tools.py

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
- 2026-11-17 f-b126: moved from guard-fails-closed to ask-before-acting-when-ambiguous beside the other question-eval techniques; the observed crash pass-through moved to the finding crashing-hook-disabled-interception (verifier b126, log 17429)
- 2026-11-17 f-fix-b127: the source's design rule restored to the statement (verifier fix-b127, log 18093): keep the hook import-free since a crashing hook passes every call through; the observed crash result stays in crashing-hook-disabled-interception
- 2026-11-18 f-fix-b131: 'with a warning' restored to the first-option fallback, dropped by the f-fix-b127 rewrite (verifier fix-b131, log 18564)
