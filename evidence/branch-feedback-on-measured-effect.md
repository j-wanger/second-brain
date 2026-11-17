---
name: Branch the agent's feedback on the measured effect of its change
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Choose the feedback by the measured result: on a regression, restore the best state and diagnose; on a near-zero gain, first check that the changed code is reached on the workload; otherwise continue.

## Sources
- sources/repos/MITIBM-FastCoder__PerfAgent.md: PerfAgent gso.yaml feedback template, speedup cuts at 1.0 and 1.2; unmeasured

## History
- 2026-11-17 b98: created from the PerfAgent repo study
