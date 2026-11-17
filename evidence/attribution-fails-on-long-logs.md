---
name: Model failure attribution falls toward zero as logs grow
kind: finding
attached_to:
  - {to: label-first-unrecoverable-step, as: evidence-}
---
On a failure-attribution benchmark, a model judge's step accuracy fell toward 0 as logs grew; its best was 7-9% on runs of 5 to 130 steps.

## Sources
- notes/items/arxiv-org-abs-2505-00212.md: Who&When, Fig. 4 and Table 1, GPT-4o on GAIA and AssistantBench web tasks

## History
- 2026-11-17 b76: created from Who&When
