---
name: Fewer search calls were offset by more reads
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Ranked search output cut search calls by 9.5% and cost by 8.2% on 60 tasks, but read calls rose from 8.55 to 9.98 and total tool calls rose 2.4%. One repeat; answers were never graded.

## Sources
- notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md: pgr end-to-end run, 12-turn cap
- sources/repos/entireio__pgr.md: full60 summary ($0.4030 to $0.3698 a run); a 25-task pilot had the faster unranked backend cheaper, so the cost ordering is not stable

## History
- 2026-11-16 b31: created from Entire's agentic-search post
- 2026-11-17 b123: Sources line from the pgr repo study
