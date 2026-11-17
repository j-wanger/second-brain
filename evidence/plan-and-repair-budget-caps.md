---
name: Cap total calls, plans and repairs per plan
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Budget a repair loop with a total cap and per-plan caps, such as 10 coding calls, at most 3 plans and 5 repairs per plan, and fall back to direct generation plus repair when every plan fails.

## Sources
- notes/items/arxiv-org-abs-2409-05001.md: configuration.toml

## History
- 2026-11-16 b49: created from PairCoder
