---
name: Process and scope rules were lost in compaction far more than feature requirements
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Of 269 real user constraints in 44 coding-agent sessions, 81% survived compaction; feature requirements were lost about 6% of the time, process instructions about 36% and scope exclusions about 37%.

## Sources
- notes/items/arxiv-org-abs-2610-31778.md: SWE-chat sessions from a different scaffold than the benchmark runs

## History
- 2026-11-16 b63: created from the compaction-friendly benchmarks paper
