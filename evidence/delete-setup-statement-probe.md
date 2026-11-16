---
name: Find dead test setup by deleting each setup statement
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
  - {to: measure-checker-on-a-panel, as: technique}
---
Delete each setup statement of a test in turn and rerun it against the correct implementation; a removal that changes nothing marks a configured input that does no work.

## Sources
- notes/items/arxiv-org-abs-2608-15188.md: the note's mechanical form of the rubric's dead-lever label (29 cases); inferred, untested
- notes/items/gh-trailofbits-necessist.md: Necessist removes leaf statements and calls one at a time, never assertions (removing a check can only make a test pass); one build per file selects each removal by environment variable

## History
- 2026-11-16 b26: created from the Claude-authored tests study
- 2026-11-16 b29: Sources line from Necessist and attached to measure-checker-on-a-panel (a test passing with its setup removed under-checks); statement unchanged
