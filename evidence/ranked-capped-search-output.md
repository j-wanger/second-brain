---
name: Shape search output for an agent reader
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Group search matches by file, sort files by whether they hold a definition line, then by path bucket (source, test, vendor), cap at 10 files and 3 matches each, and add a summary header with a next-step hint.

## Sources
- notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md: pgr; the note calls the evidence for the shaping weak and its keyword-prefix definition detection crude
- sources/repos/entireio__pgr.md: search.rs and ranking.rs: definition-match files first, then source, test, low-priority paths; a best_next_step pointer, 180-character lines, an explicit truncation note and a no-match hint

## History
- 2026-11-16 b31: created from Entire's agentic-search post
- 2026-11-17 b123: Sources line from the pgr repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): search tool output shaped for an agent reader
