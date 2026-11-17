---
name: A self-improving coding agent scored below its base model on reasoning tasks
kind: finding
attached_to:
  - {to: scaffold-self-improvement-varies-by-task, as: evidence+}
---
On AIME and GPQA the self-improvement loop gave little, and the whole system scored below its base reasoning model used alone.

## Sources
- notes/items/arxiv-org-abs-2504-15228.md: SICA Section 4.1, against o3-mini alone

## History
- 2026-11-16 b67: created from the SICA paper
- 2026-11-17 f-b67: moved from cost-beside-accuracy to scaffold-self-improvement-varies-by-task (verifier b67, log 10432): the finding involves no cost, and b67's store_gap said no idea covered it; statement unchanged
