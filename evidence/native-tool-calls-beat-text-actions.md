---
name: "Native tool calling beat text-action formats on a tool-agent benchmark"
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
On one tool-agent benchmark domain with one model, native tool calling scored pass^1 0.420, against 0.365 for text actions (Act) and 0.325 for reasoning plus text actions (ReAct); ReAct overtook Act from pass^2.

## Sources
- sources/repos/JunjieChen0__SimGlot.md: vendored tau-bench README table, airline only, gpt-4o; the README calls these tasks outdated; trial counts not stated

## History
- 2026-11-23 b177: created from SimGlot note item 9 (measurement lens)
