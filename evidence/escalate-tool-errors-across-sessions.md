---
name: Escalate a tool's errors only when they recur across distinct sessions
kind: technique
attached_to:
  - {to: lesson-reach-needs-independent-cases, as: technique}
---
Raise a tool to a top-priority alert only when its errors appear in at least 3 distinct sessions, excluding sub-agents and diagnostic sessions; separately flag a run of 150 tool calls with no user message as runaway.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/friction/signal.go and p0.go (unmeasured)

## History
- 2026-11-17 b134: created from the agentsview repo study
