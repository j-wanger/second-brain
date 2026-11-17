---
name: Agent-written tests held more static flakiness candidates
kind: finding
attached_to:
  - {to: check-new-tests-for-flakiness, as: evidence+}
---
The static flakiness-candidate rate was 0.41-0.44 for agent-written test files against 0.30 for human ones, driven by non-determinism (5.2% against 3.1%) and file I/O.

## Sources
- notes/items/arxiv-org-abs-2607-12068.md: Tables IV and VIII; static call patterns only, no confirmed-flaky results reported, and open() on fixtures is usually fine

## History
- 2026-11-17 b73: created from the agent-versus-human test quality paper
