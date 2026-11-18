---
name: Agents sat stuck for a day on hanging tests
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Agents were observed stuck for more than 24 hours on hanging tests, so every command got limits held outside the code being run: SIGKILL after a grace period, a kernel memory cap and scoped runs.

## Sources
- sources/repos/wilsonzlin__fastrender.md: docs/resource-limits.md; anecdotal, no incident count

## History
- 2026-11-18 b163: created from the FastRender repo study; an observed failure without outside limits
