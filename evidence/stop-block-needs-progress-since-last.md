---
name: Block a stop again only if progress grew since the last block
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A stop-blocking hook blocks only while a persisted block counter is under 20 and the run's progress ledger grew since the last block; otherwise it allows the stop, so blocking cannot loop forever.

## Sources
- notes/items/gh-othmanadi-planning-with-files.md: planning-with-files gate-stop.sh, opt-in gated mode

## History
- 2026-11-16 b62: created, from the planning-with-files repo
