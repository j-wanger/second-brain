---
name: Abort a loop that compaction did not break
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
After auto-compaction, watch the next 3 tool calls and abort the run if one tool repeats with identical arguments and an identical result; repeated arguments alone can be legitimate polling.

## Sources
- sources/repos/openclaw__openclaw.md: post-compaction-loop-guard.ts (unmeasured)

## History
- 2026-11-18 b147: created from the OpenClaw repo study
