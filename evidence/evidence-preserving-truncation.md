---
name: Shorten an eval context by dropping filler, never the evidence
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
When a test history exceeds a model's window, drop up to two filler sessions before the old evidence and two after the new, then random sessions between them, never the evidence sessions; mark the truncated settings.

## Sources
- sources/repos/icedreamc__STALE.md: run_target_model.py phases 1 to 3; the README marks truncated settings with an asterisk

## History
- 2026-11-17 b132: created from the STALE repository
