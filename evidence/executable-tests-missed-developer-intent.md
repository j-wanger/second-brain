---
name: Agent-updated tests ran far more often than they matched the developer's update
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Updating tests after a code change, agents' tests were executable 87.7 to 99.2% of the time, but executability exceeded similarity to the developer's modifications by 33.7 to 48.9 points.

## Sources
- sources/repos/iSEngLab__TEBench.md: similarity is token-level Jaccard against one developer ground truth, framed as a reference, not an absolute oracle; runs per setup not stated

## History
- 2026-11-17 b132: created from the TEBench repository
