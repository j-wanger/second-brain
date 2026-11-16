---
name: Shape search output for an agent reader
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Group search matches by file, sort files by whether they hold a definition line, then by path bucket (source, test, vendor), cap at 10 files and 3 matches each, and add a summary header with a next-step hint.

## Sources
- notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md: pgr; the note calls the evidence for the shaping weak and its keyword-prefix definition detection crude

## History
- 2026-11-16 b31: created from Entire's agentic-search post
