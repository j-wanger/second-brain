---
name: A stop guard that parsed the transcript allowed every stop
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
An earlier stop guard that parsed the session transcript always saw zero tasks and allowed every stop, silently reproducing the empty-result failure it was meant to prevent.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: scripts/eval_stop_guard.py comments on the earlier version; one observed failure

## History
- 2026-11-17 f-b126: created (verifier b126, log 17428): an observed result about the stop-guard technique, moved off its Sources line into its own finding
