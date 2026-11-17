---
name: A periodic advisor broke more runs than rule-triggered advice
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Fixed rule messages alone gave +0 to +5.8 points; an advisor called every 5 steps gave +2 to +13 but broke 11-17 previously passing runs per model, against 2-7 when the advisor spoke only on a rule hit.

## Sources
- notes/items/arxiv-org-abs-2608-06701.md: LivePlan ablation, SWE-bench Pro; single runs

## History
- 2026-11-16 b51: created from LivePlan
