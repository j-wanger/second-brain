---
name: Score a patch's tests fixed and tests broken separately
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Report recall, the share of fail-to-pass tests fixed, and precision, fixed over fixed plus broken pass-to-pass tests, as separate numbers, so "did not finish" is told apart from "broke things".

## Sources
- notes/items/arxiv-org-abs-2603-13428.md: SWE-Milestone Sec. 5.1

## History
- 2026-11-16 b26: created from SWE-Milestone
