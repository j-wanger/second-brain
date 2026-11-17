---
name: A localization agent's lead shrank on issues newer than training data
kind: finding
attached_to:
  - {to: benchmark-contamination, as: evidence+}
---
Against a general agent on the same model, a localization agent led on SWE-bench Lite (file Acc@5 94.2 vs 90.2, function Acc@10 77.4 vs 70.1) but nearly tied on post-cutoff issues (83.4 vs 79.8; 59.3 vs 59.1).

## Sources
- notes/items/arxiv-org-abs-2503-09089.md: LocAgent against OpenHands with Claude-3.5, Tables 4-8; contamination of SWE-bench Lite is the note's inference

## History
- 2026-11-16 b66: created from the LocAgent paper
