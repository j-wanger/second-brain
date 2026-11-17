---
name: Wait on the properties a command changed last
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
Record the page mutations a command causes, take the three properties changed last in its end state, and insert a wait until all three hold, instead of a fixed sleep after the command.

## Sources
- notes/items/arxiv-org-abs-2402-09745.md: WEFix Section 3.2; the public fixer is commented out, so read from the paper, not run; where no target is known, a quiet-period wait is the note's inference

## History
- 2026-11-17 f-b78: created (verifier b78, log 11965): WEFix's oracle moved off wait-on-produced-state, whose recipe the source does not give
