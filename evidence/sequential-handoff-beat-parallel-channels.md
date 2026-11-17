---
name: One ordered handoff beat parallel agents with any channel
kind: finding
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: evidence+}
---
On 85 colliding request pairs, one agent seeing both scored 62% joint success, unaware parallel agents 16%, a one-sentence peer notice 26% (not significant), messaging 20%, sync points 22%, and one sequential handoff 54% at about the oracle's cost.

## Sources
- notes/items/arxiv-org-abs-2611-00314.md: ParallACT Table 1, Claude Code with Opus 4.8 only; exact McNemar tests

## History
- 2026-11-16 b52: created from ParallACT
