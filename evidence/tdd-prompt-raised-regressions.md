---
name: Test-first procedure text in the prompt raised regressions
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Adding test-driven-development procedure instructions to a coding agent's prompt raised test-level regressions from 6.08% to 9.94%, with resolution unchanged at 31%.

## Sources
- notes/items/arxiv-org-abs-2603-17973.md: TDAD Table 4, Qwen3-Coder 30B, 100 instances, no significance test; P2P failures 562 to 799

## History
- 2026-11-16 b51: created from TDAD
