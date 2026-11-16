---
name: One seed agent's train score differed across methods' runs
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
One self-improvement framework reports the same seed agent's train score as 70.0%, 58.0% and 66.0% on MiniSWE under three methods, before any evolution could differ; the note reads the spread as run-to-run noise.

## Sources
- notes/items/gh-simple-agent-lab-rsihub.md: RSIHub README; apparently single runs, and its full-benchmark score includes train tasks (the note's reading)

## History
- 2026-11-16 b23: created from RSIHub
