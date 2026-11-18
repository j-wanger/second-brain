---
name: A broad label overstated search's share of agent calls
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Of 202,142 tool calls from 766 coding-agent sessions, 48.8% were labelled search-related, but that count included 48,322 file reads; pure search was roughly 25% of calls.

## Sources
- notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md: trace mining on one public repo; the 25% figure is the note author's arithmetic
- sources/repos/entireio__pgr.md: the search-usage analysis over 1,983 checkpoints; reads 49.0%, bash search fallback 23.5%, grep 23.5% of search-related calls

## History
- 2026-11-16 b31: created from Entire's agentic-search post
- 2026-11-17 b123: Sources line from the pgr repo study
