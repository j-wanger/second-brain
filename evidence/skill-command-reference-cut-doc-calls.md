---
name: Adding a command reference to a skill cut the agent's documentation lookups
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Adding 162 words of command reference to a skill (448 to 610 words) let an agent supply requested commands in 4/4 questions against 0/4, cut documentation shell calls from 26 to 6, and kept boundaries 16/16.

## Sources
- sources/repos/yongjip__mergetrain.md: benchmarks/operator_guidance/report-2026-09-05.md; 16 frozen questions, one run each per arm; input tokens fell 643,203 to 290,526, confounded by caching and concurrency

## History
- 2026-11-18 b164: created from the mergetrain repo study
