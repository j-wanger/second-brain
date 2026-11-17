---
name: The summarizer saw each tool result only up to a cap
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
One harness capped each tool result before summarization, so a 96k-char document reached the compaction summarizer as about 1.9k chars.

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench reconstruction of the serialized summarizer input; pi 0.84.3, later versions may differ

## History
- 2026-11-16 b59: created from ARCBench
