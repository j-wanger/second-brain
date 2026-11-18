---
name: Escalate a tool's errors only when they recur across distinct sessions
kind: technique
attached_to:
  - {to: lesson-reach-needs-independent-cases, as: technique}
---
Raise a tool to a top-priority alert only when its errors appear in at least 3 distinct sessions, excluding sub-agents and diagnostic sessions.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/friction/signal.go and p0.go (unmeasured)

## History
- 2026-11-17 b134: created from the agentsview repo study
- 2026-11-18 f-b134: the 150-tool-calls runaway flag moved out to an Implementations line on limits-outside-the-agent; it is a loop limit, not scaling a lesson to independent cases (verifier b134, log 18484)
