---
name: Run in-process sub-agents in the foreground
kind: technique
attached_to:
  - {to: turn-end-is-not-work-end, as: technique}
---
Disable background sub-agents so a turn cannot end before its sub-agents finish and deliver findings on a later turn nobody reads; sub-agents launched together still run concurrently, and results of turns the harness did not submit are ignored.

## Sources
- sources/repos/open-inspect__background-agents.md: packages/sandbox-runtime/src/sandbox_runtime/harness/claude_env.py and docs/CLAUDE_AGENT.md (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
