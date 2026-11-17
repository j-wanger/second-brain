---
name: Skip the tool nudge on long output; suggest a viewer tool instead
kind: technique
attached_to:
  - {to: write-tools-during-the-task, as: technique}
---
Append a reflection nudge after every tool result asking whether a tool would help, but skip it when the output exceeds 10,000 characters; the truncation warning then suggests writing a viewer tool.

## Sources
- notes/items/arxiv-org-abs-2511-13646.md: Live-SWE-agent action_observation_template

## History
- 2026-11-16 b54: created from Live-SWE-agent
