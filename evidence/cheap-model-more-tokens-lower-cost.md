---
name: The smaller model used more tokens but cost a twentieth as much
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Under one optimized harness on 100 tasks, a small model used 1,230,874.82 tokens per task against 450,295.58 for a large one, yet cost $0.0568 against $1.1858, so token counts misstate cost.

## Sources
- sources/repos/rsi-gear__gear.md: marketing-token-cost.md; list-price estimates, not bills; pass rates 53% against 57% per the README

## History
- 2026-11-18 b153: created from the Gear repo study
