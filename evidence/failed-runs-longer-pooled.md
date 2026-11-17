---
name: Failed agent runs were longer across tasks, without a difficulty control
kind: finding
attached_to:
  - {to: judge-run-monitors-within-task, as: evidence+}
---
Pooled across tasks, failed runs were longer than successful ones in all six agent-benchmark cells, by 12.6% to 82.5%, with failure variance up to about 3x. No test or control for task difficulty was reported.

## Sources
- notes/items/arxiv-org-abs-2511-00197.md: SWE-agent, OpenHands and Prometheus on SWE-bench Lite and Verified; base models differ across agents

## History
- 2026-11-17 b74: created from the trajectory study (2511.00197)
