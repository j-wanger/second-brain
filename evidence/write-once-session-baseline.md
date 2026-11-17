---
name: A per-session baseline is written once, and failed lookups stay visible
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
At session start, record HEAD plus a blob of every already-dirty file, write-once per session id, so a compaction re-fire cannot move the baseline. Give each changed file a verdict; a failed lookup goes to a visible unverifiable bucket.

## Sources
- notes/items/gh-tillmeier-claude-code-guardrails.md: session-start.sh and scripts/scope-delta.sh (FULL, DELTA, UNCHANGED or LIKELY); unmeasured

## History
- 2026-11-16 b47: created from the claude-code-guardrails study
