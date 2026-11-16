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

## History
- 2026-11-16 b20: created from the continual harness-evolution paper
