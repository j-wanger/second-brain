---
name: Block session end while an eval run is live, capped by wall clock
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A stop hook blocks the session from ending while the eval run's pidfile (pid plus process-start marker) is live, capped at 180 minutes; it rejects silence detection because quiet is not stuck.

## Sources
- notes/items/gh-fullsend-ai-agent-eval-harness.md: scripts/eval_stop_guard.py; it fails open on error and disables itself on Windows
- sources/repos/fullsend-ai__agent-eval-harness.md: scripts/eval_stop_guard.py

## History
- 2026-11-16 b45: created from the agent-eval-harness study
- 2026-11-16 f-b45: moved from limits-outside-the-agent to enforce-advice-at-action-points (verifier b45, log 6585): it keeps the session from ending while a run is live, not a budget or stop switch on self-scheduled work
- 2026-11-17 b126: Sources line added from the agent-eval-harness repo study
- 2026-11-17 f-b126: agent-eval-harness Sources line keeps the file path only; the inert earlier version is now the finding transcript-parsing-stop-guard-inert (verifier b126, log 17428)
