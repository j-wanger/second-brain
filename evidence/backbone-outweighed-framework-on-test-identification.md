---
name: Swapping the backbone moved test identification more than swapping the agent framework
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Finding which tests a code change affects, seven agent setups fell within a 3.7-point F1 band; backbone variation contributed about 3.6 F1 points and framework variation about 1.2.

## Sources
- sources/repos/iSEngLab__TEBench.md: README summary of the paper, 314 tasks from 10 Java projects; runs per setup not stated

## History
- 2026-11-17 b132: created from the TEBench repository
