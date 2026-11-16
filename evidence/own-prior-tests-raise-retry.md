---
name: The agent's own earlier passing tests nearly doubled retry success
aliases: [prior passing tests on request]
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
  - {to: induce-routines-from-successes, as: evidence+}
---
Giving a test-writing agent its own passing tests for smaller prerequisite requirements raised retry success from 39 to 74 of 100.

## Sources
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench Sec. 5.5, preliminary probe

## History
- 2026-11-16 b9: created from Req2Test-Bench
