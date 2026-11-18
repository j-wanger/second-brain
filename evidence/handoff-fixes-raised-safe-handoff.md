---
name: Fixing a tool's handoff text and checks raised safe agent handoffs
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
For a merge-queue tool, removing copied-SHA options from its handoff instructions and rejecting mismatched SHAs raised safe handoff from 2/3 to 3/3; an earlier fix to queue resolution and the stop boundary raised it from 0/3 to 3/3.

## Sources
- sources/repos/yongjip__mergetrain.md: docs/agent-adoption-benchmark.md; 3 trials per cell, one model and client, one task family; runtime and instruction changes moved together; Wilson interval about 43.9%-100%

## History
- 2026-11-18 b164: created from the mergetrain repo study
