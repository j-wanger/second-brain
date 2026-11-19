---
name: Clearing tool results before summarizing beat summary-only compaction
kind: finding
attached_to:
  - {to: clear-old-tool-results, as: evidence+}
---
Clearing old tool results before summarizing kept constraint text 15% of the time against 8% for summary-only compaction, with 12482 against 13583 mean prompt tokens and 0.9 against 1.4 compactions per run.

## Sources
- sources/repos/Qin-sor__agent-context-lab.md: README, 90 runs on deepseek-chat, tasks of 4 to 7 steps; a later cache experiment found clearing raised total input cost once cache hits were priced

## History
- 2026-11-17 b102: created from the agent-context-lab repo note
- 2026-11-19 b169: moved from keep-loaded-context-small to clear-old-tool-results (consolidation): measures clearing old tool results against summary-only
