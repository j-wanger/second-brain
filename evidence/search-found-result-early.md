---
name: A 50-call suite search found its result by call 9
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
In both example runs of a 50-call test-suite search, the delivered suite was found by call 9, while the full budget cost 40 to 70 minutes and about 0.6 to 1.0 million tokens per module.

## Sources
- notes/items/arxiv-org-abs-2610-15964.md: the two example runs' result.json; an early stop would save most of the cost (the note's inference)

## History
- 2026-11-16 b56: created from TeSearch
