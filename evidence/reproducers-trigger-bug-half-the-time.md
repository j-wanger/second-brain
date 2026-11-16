---
name: Agent-written reproducers triggered the bug only about half the time
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Agent-written reproducers triggered the bug only about 40-57% of the time. Adding localization context raised successful samples from 614 to 697 of 1,500, helping 27 of 50 issues and hurting 3.

## Sources
- notes/items/arxiv-org-abs-2506-08311.md: Section 6.1, one model on 50 issues; lower temperature helped slightly (46% against 42-43%), higher temperature found new error types, not successes

## History
- 2026-11-16 b16: created from the program-repair agent trajectory study
