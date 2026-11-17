---
name: Block session end while an eval run is live, capped by wall clock
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A stop hook blocks the session from ending while the eval run's pidfile (pid plus process-start marker) is live, capped at 180 minutes; it rejects silence detection because quiet is not stuck.

## Sources
- notes/items/gh-fullsend-ai-agent-eval-harness.md: scripts/eval_stop_guard.py; it fails open on error and disables itself on Windows

## History
- 2026-11-16 b45: created from the agent-eval-harness study
