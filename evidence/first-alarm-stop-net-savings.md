---
name: Stopping at a monitor's first alarm would save about a quarter to a third of steps
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence+}
---
Counterfactually stopping terminal-agent runs at a prefix monitor's first alarm would save 27%-39% of failing-run steps at a cost of 1.4%-5.5% of successful-run steps, net 25%-34%; the higher-recall monitor netted 33.8% against 33.2%.

## Sources
- sources/repos/xz-Sean__cli_trajectory_analysis.md: results/findings_RQ123.md and docs/oracle_VARIANTS.md; computed from logs, counting only alarms at or after lock-in; monitor cost not included

## History
- 2026-11-18 b164: created from the Failure as a Process replication package
