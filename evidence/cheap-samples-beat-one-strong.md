---
name: Several cheap samples beat one strong-model sample at lower cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Five samples from a cheaper model beat one GPT-4o or Claude 3.5 Sonnet sample and cost over 3x less. At fixed FLOPs the smaller model won on MATH and MiniF2F, the larger one on CodeContests.

## Sources
- notes/items/arxiv-org-abs-2407-21787.md: Brown et al.; oracle coverage, not a picked sample

## History
- 2026-11-16 b16: created from Large Language Monkeys
