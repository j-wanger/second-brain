---
name: For two gpt-oss backbones, a calibrated MCP fault profile cut task completion 60% and the larger model kept no more of its score
kind: finding
attached_to:
  - {to: plant-a-fault-to-run-the-recovery-path, as: evidence+}
---
In a 1,350-cell factorial study (three stacks, two gpt-oss backbone scales, 25 tasks, three seeds), an 18-rule calibrated MCP fault profile cut task completion score 60% (8.08 to 3.23); the larger backbone was not more fault tolerant.

## Sources
- sources/web/arxiv-2610-32555.md: both backbones from one model family under one serving setup; three seeds per cell and zero-dose cells limit per-task power; the authors say capability and resilience rankings need not agree, which they note rather than test

## History
- 2026-11-24 b184: created; evidence+ on plant-a-fault-to-run-the-recovery-path: a fault-free score did not show how the agents held up under planted faults
