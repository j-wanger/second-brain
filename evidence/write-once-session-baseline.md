---
name: A per-session baseline is written once, and failed lookups stay visible
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
At session start, record HEAD plus a blob of every already-dirty file, write-once per session id, so a compaction re-fire cannot move the baseline. Give each changed file a verdict; a failed lookup goes to a visible unverifiable bucket.

## Sources
- notes/items/gh-tillmeier-claude-code-guardrails.md: session-start.sh and scripts/scope-delta.sh (FULL, DELTA, UNCHANGED or LIKELY); unmeasured
- sources/repos/tillmeier__claude-code-guardrails.md: repo study: hooks/session-start.sh keeps the recorded baseline on a compact or resume re-fire and only re-exports it

## History
- 2026-11-16 b47: created from the claude-code-guardrails study
- 2026-11-18 b159: Sources line from the claude-code-guardrails repo study; statement unchanged
