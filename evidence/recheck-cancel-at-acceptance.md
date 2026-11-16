---
name: Recheck deadline and cancel state when accepting a result
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Recheck the original deadline and cancellation state at the moment a verdict is accepted, after output is read and the process reaped, so a late cancel cannot turn into a clean completion.

## Sources
- notes/items/arxiv-org-abs-2610-10961.md: the fix for the cancel-during-reaping false success

## History
- 2026-11-16 b34: created from the cross-provider review fault-injection study
