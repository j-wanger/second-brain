---
name: "A judge's rubric scale usually beat a conflicting system-prompt scale"
kind: finding
attached_to:
  - {to: state-precedence-between-instruction-files, as: mixed}
---
When a model judge's system prompt asked for a 1 to 5 score but its rubric stated another scale, the rubric usually won: in one 1,449-sample corpus every value was already on the rubric's scale.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: an upgrade note, not a designed experiment; one corpus, judge model not stated; rubrics that leave the scale to the config are said to shift more

## History
- 2026-11-23 b177: created from agent-eval-harness note item 22 (measurement lens)
