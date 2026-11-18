---
name: A save-before-compaction notice raised accuracy
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
A notice telling the agent to save facts before compaction raised judged accuracy on a sealed long-conversation benchmark from 51.7% to 63.0% (+11.3 points); evidence saved rose from 39.6% to 60.7%, and cost per correct answer by 5%.

## Sources
- sources/repos/garrytan__gbrain.md: docs/eval/decisions/p4-heldout-pressure; one model run once; one of 24 conversations dropped; 309 compaction segments got no notice

## History
- 2026-11-17 b126: created from the gbrain repo study
