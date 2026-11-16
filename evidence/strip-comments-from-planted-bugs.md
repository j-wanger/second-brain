---
name: Strip comments from generated bugs before anyone sees them
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Remove comments from every model-generated mutant before it reaches a judge, grader or agent: generated mutants often carry a comment that states the bug, which leaks the answer.

## Sources
- notes/items/arxiv-org-abs-2501-12862.md: from ACH's judge result; the rule for graders and agent context is the note's inference

## History
- 2026-11-16 b25: created from ACH
