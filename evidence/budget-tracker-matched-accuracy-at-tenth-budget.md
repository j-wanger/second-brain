---
name: On web-search benchmarks, a per-iteration budget status block matched ReAct's accuracy with a tenth of the tool-call budget
kind: finding
attached_to:
  - {to: state-budget-standing-each-cycle, as: evidence+}
---
On BrowseComp-style search tasks, a prompt-level Budget Tracker appending remaining and used tool-call budget each iteration matched ReAct's accuracy at budget 10 against 100, with 40.4% fewer search calls, 21.4% fewer browse calls and 31.3% lower overall cost.

## Sources
- sources/web/arxiv-2511-17006.md: Liu et al.; search and browse agents on BrowseComp, BrowseComp-ZH and HLE-Search with Gemini-2.5-Flash, Gemini-2.5-Pro and Claude-Sonnet-4; averaged across three runs; budget is a tool-call count, not tokens or time; gains at equal budget are a few points

## History
- 2026-11-24 b183: created; evidence+ on state-budget-standing-each-cycle, a measured case of pushing budget standing each cycle helping
