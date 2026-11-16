---
name: Judged token waste varied more by task than model, and by harness
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: record-harness-version, as: evidence+}
---
About 18% of output tokens were judged waste, mostly detours. Waste varied more by task than by model, and with the same model and task one harness produced over four times the reasoning of another.

## Sources
- notes/items/arxiv-org-abs-2611-07238.md: §5-7; no judge model named and no human agreement check; the code's default judge is the same model as the validated trajectories, so self-judging bias is possible

## History
- 2026-11-16 b20: created from the token-waste paper
