---
name: Resolve a finding only when a complete run at a new revision drops it
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Mark a finding resolved only when it is missing from a complete full review at a different head commit; absence from a partial run or a run of the same revision resolves nothing.

## Sources
- notes/items/gh-the-pr-agent-pr-agent.md: review_finding_state.py; unmeasured

## History
- 2026-11-16 b54: created from PR-Agent
