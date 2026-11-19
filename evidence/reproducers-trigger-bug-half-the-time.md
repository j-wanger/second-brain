---
name: Agent-written reproducers triggered the bug only about half the time
kind: finding
attached_to:
  - {to: give-the-located-target, as: evidence+}
---
Agent-written reproducers triggered the bug only about 40-57% of the time. Adding localization context raised successful samples from 614 to 697 of 1,500, helping 27 of 50 issues and hurting 3.

## Sources
- notes/items/arxiv-org-abs-2506-08311.md: Section 6.1, one model on 50 issues; lower temperature helped slightly (46% against 42-43%), higher temperature found new error types, not successes
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: T9, success 47.3% at temperature 0.2 against 43.2% at 1.0, while error types per issue rose 2.08 to 2.76; 40.8% of issues insensitive

## History
- 2026-11-16 b16: created from the program-repair agent trajectory study
- 2026-11-17 b86: Sources line from the study's supplementary repo
- 2026-11-19 b170: moved from measure-checker-on-a-panel to give-the-located-target (consolidation): the comparison is reproducer success with and without localization context, the located-target claim (sibling localization-helped-small-solver-most sits there); no checker is scored on valid and wrong candidates
