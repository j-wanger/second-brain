---
name: On SWE-rebench agent traces, memory burst during tool calls, so a static cap wasted memory or killed processes
kind: finding
attached_to:
  - {to: bound-helper-process-footprint, as: mixed}
---
98.5% of agent memory bursts came during tool calls, peak-to-average up to 15.4; a static limit at peak wasted over 90% of memory, at average it OOM-killed. In replay, per-tool-call control raised survival from 66% to 100%.

## Sources
- sources/web/arxiv-2602-09345.md: 144 SWE-rebench tasks (111 with GLM, 33 with Haiku), one agent framework; the 66% versus 100% survival is one trace-replay scenario in which the baseline OOM-kills one low-priority process; the controller is a proof-of-concept prototype evaluated only by trace replay

## History
- 2026-11-24 b184: created; mixed on bound-helper-process-footprint: a fixed per-process cap failed either way, while a cap that followed tool-call phases held
