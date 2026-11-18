---
name: A hook answers the agent's questions in a headless eval
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
In headless evals, a pre-tool hook answers the agent's questions from a per-case override, else a small model given the case files, else the first option with a warning. Keep the hook import-free: a crashing hook disables all interception.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: skills/eval-run/scripts/tools.py; the crash pass-through was observed on a real eval run

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
