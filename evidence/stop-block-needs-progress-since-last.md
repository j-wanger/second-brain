---
name: Block a stop again only if progress grew since the last block
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A stop-blocking hook blocks only while a persisted block counter is under 20 and the run's progress ledger grew since the last block; otherwise it allows the stop, so blocking cannot loop forever.

## Sources
- notes/items/gh-othmanadi-planning-with-files.md: planning-with-files gate-stop.sh, opt-in gated mode
- notes/items/gh-langchain-ai-langgraph.md: LangGraph's static breakpoint fires only when some channel changed since the last interrupt, so a resume does not stop there forever (read in code)
- sources/repos/OthmanAdi__planning-with-files.md: later repo study; check-complete.sh lists all five guards, and the gate judges the plan on disk, not the transcript

## History
- 2026-11-16 b62: created, from the planning-with-files repo
- 2026-11-17 b68: Sources line from LangGraph
- 2026-11-17 b101: Sources line from the planning-with-files repo study
