---
name: Protocols with equal final tests differed over fourfold in cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On one task and model, four single- and multi-agent protocols all passed 215/215 tests, yet one cost $1.0728 and 4.66M tokens against $0.2369 and 0.97M, needing 8 subagent attempts, 2 merge conflicts and 1 scope violation.

## Sources
- sources/repos/KaituoZhang__AsynCodeBench.md: docs/EVALUATION_METRICS.md; a pre-bundle pilot, one task, one model, apparently one run per protocol

## History
- 2026-11-17 b97: created from the AsynCodeBench repo study
