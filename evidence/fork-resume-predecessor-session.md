---
name: Question a predecessor by resuming a fork of its session
kind: technique
attached_to:
  - {to: share-full-traces-between-agents, as: technique}
---
To ask a predecessor agent about its work, fork and resume its saved session with full context, leaving the original unmodified, instead of parsing its logs.

## Sources
- sources/repos/gastownhall__gastown.md: internal/cmd/seance.go spawns claude --fork-session --resume; unmeasured

## History
- 2026-11-17 b127: created from the Gas Town repo study
