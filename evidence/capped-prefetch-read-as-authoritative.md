---
name: Prefetch capped evidence and tell the agent not to re-investigate
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before the agent runs, a script gathers capped evidence into one file (30 PRs, 60 review comments, 400 characters each, a 90-day window); the prompt calls it authoritative, forbids re-reading it, and asks for noop if it supports nothing.

## Sources
- sources/repos/githubnext__gh-cao.md: the curator workflow's prefetch step and prompt; read, not run

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
