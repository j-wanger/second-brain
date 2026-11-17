---
name: Score an unresolved outcome as a penalty, never drop it
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Treat an unresolved dependency as a failure outcome, scored as the checkpoint count plus one, not as missing data; averaging only resolved cases makes a system that solves one easy dependency look strong.

## Sources
- sources/repos/KaituoZhang__AsynCodeBench.md: docs/EVALUATION_METRICS.md and campaign.py (unmeasured)

## History
- 2026-11-17 b97: created from the AsynCodeBench repo study
