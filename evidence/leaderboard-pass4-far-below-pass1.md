---
name: A benchmark's best agent solved far fewer tasks every time than once
kind: finding
attached_to:
  - {to: report-repeat-success, as: evidence+}
---
On a tool-agent benchmark's leaderboard, the best tool-calling agent fell from pass^1 0.460 to pass^4 0.225 in one domain and from 0.692 to 0.462 in another.

## Sources
- sources/repos/sierra-research__tau-bench.md: README leaderboard; the README calls these tasks outdated; trial counts and the user-simulator model for the rows are not stated; ReAct and Act with gpt-4o scored below plain tool calling on airline
- sources/repos/JunjieChen0__SimGlot.md: the same leaderboard vendored into another repo, so not an independent measurement

## History
- 2026-11-18 b155: created from the tau-bench repo study
- 2026-11-23 b177: Sources line added from SimGlot's vendored copy
