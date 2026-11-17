---
name: Fire corrective reminders on code-detected events instead of a model observer
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Trigger a corrective reminder with code on the event itself: the same tool call with the same arguments three times, repeated edits to one file, or a tool error not followed by a changed call.

## Sources
- notes/items/arxiv-org-abs-2602-17037.md: the note's inference from Wink's loop and tool-failure categories; untested

## History
- 2026-11-16 b50: created from Wink
