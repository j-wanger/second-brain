---
name: Record output that cannot be applied or parsed as an error, not zero
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a patch does not apply or a file does not parse, record an error for that item, never a zero score, so measurement failures stay apart from real results.

## Sources
- notes/items/parsimony-lasu-dev.md: Parsimony applies each patch in memory with strict context checks
- notes/items/gh-metr-task-standard.md: the task driver splits grader stdout on a fixed separator and maps outcomes to named statuses (processFailed, noScore, scoreWasNaN); a non-zero exit or unparseable output never becomes a score

## History
- 2026-11-16 b15: created from Parsimony
- 2026-11-16 b22: Sources line from the METR Task Standard
