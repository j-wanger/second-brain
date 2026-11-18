---
name: A headless agent-team run ended before its shutdown
kind: finding
attached_to:
  - {to: turn-end-is-not-work-end, as: evidence+}
---
In one experimental agent-teams test the ping-pong exchange finished in about 13 seconds in print mode, but the session terminated before the lead could send shutdown requests, leaving orphaned team and task files; one inbox file was never written.

## Sources
- sources/repos/slopus__happy.md: docs/research/agent-teams-claude-code.md; one prompt run once in print mode and once interactively, behind an experimental flag; the requested team name was also ignored

## History
- 2026-11-18 b156: created from the Happy repo study
