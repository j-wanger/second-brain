---
name: A much faster search tool barely moved wall clock
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
A faster search backend cut median search time from 14.7 ms to 1.7 ms, yet a coding agent's wall clock moved only from 38.6 s to 37.0 s; tool execution was under 0.5% of wall clock.

## Sources
- notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md: fff backend against the default, same agent harness
- sources/repos/entireio__pgr.md: the public 60-task benchmark summary; 1 repeat per condition, one model, max 12 turns, no significance test

## History
- 2026-11-16 b31: created from Entire's agentic-search post
- 2026-11-17 b123: Sources line from the pgr repo study
