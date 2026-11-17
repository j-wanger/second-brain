---
name: Each harness kept its own failure pattern across models
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With the model swapped, each of three harnesses kept its failure pattern: one stopped voluntarily, one falsely finished or ran out of turns, one timed out. Two harnesses differed about 1.4-1.8x in cost per solved task.

## Sources
- notes/items/arxiv-org-abs-2607-22585.md: Goose, OpenHands-SDK and OpenCode with two models on 50 tasks, one trial per cell; system prompts near identical, so tools, pre-loading and retry logic varied

## History
- 2026-11-17 b71: created from the scaffold-effect paper
