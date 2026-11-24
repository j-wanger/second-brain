---
name: Scoping each memory request to the asker's sources ended cross-scope reads
kind: finding
attached_to:
  - {to: agent-reads-with-askers-access, as: evidence+}
---
Scoping each memory request to the asker's granted sources cut cross-scope reads from 76 of 99 and 72 of 100 trials to 0 of 197, and raised pass by 61 and 65 points on two harnesses.

## Sources
- sources/repos/garrytan__g-harness-evals.md: CHANGELOG; dev, a candidate retested after a look; the pass gain mainly reflects no longer failing the cross-scope rule; no harness sent its own source list, so the denial path never ran

## History
- 2026-11-23 b179: created from g-harness-evals note item 32 (measurement lens)
