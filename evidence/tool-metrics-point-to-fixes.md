---
name: Read tool-call metrics as pointers to what to fix
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Record accuracy, tool calls, tool errors, tokens and runtime per task. Redundant calls point to bad pagination or limits; repeated invalid-parameter errors point to bad descriptions.

## Sources
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: the post's evaluation process

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post
