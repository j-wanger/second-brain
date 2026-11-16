---
name: Find dead test setup by deleting each setup statement
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Delete each setup statement of a test in turn and rerun it against the correct implementation; a removal that changes nothing marks a configured input that does no work.

## Sources
- notes/items/arxiv-org-abs-2608-15188.md: the note's mechanical form of the rubric's dead-lever label (29 cases); inferred, untested

## History
- 2026-11-16 b26: created from the Claude-authored tests study
