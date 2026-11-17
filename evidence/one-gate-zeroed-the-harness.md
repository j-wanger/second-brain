---
name: One verification gate took a harness from 96% to 0%
kind: finding
attached_to:
  - {to: rescore-earlier-tasks-after-evolving, as: evidence+}
  - {to: record-harness-version, as: evidence+}
---
Adding one change at a time to the best SWE harness: a verification gate took SWE from 96% to 0%; a workflow change took it to 66% and raised time 235%; a budget change kept 96% and raised time 79%.

## Sources
- notes/items/arxiv-org-abs-2611-03219.md: Table 1; one seed harness and model, in-sample scores on 50 tasks
- sources/repos/THU-Agent__continual-harness-evolution.md: the study's repo README restates the conflict-injection table (96.0 to 0.0, 66.0 with time 245.5 s to 821.5 s, budget 96.0 at 439.7 s); one harness, 50 tasks, temperature 0

## History
- 2026-11-16 b20: created from the continual harness-evolution paper
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
