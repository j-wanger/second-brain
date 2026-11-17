---
name: A fixed system prompt forces the memory read at session start
kind: technique
attached_to:
  - {to: memory-timing-schedule, as: technique}
---
When the memory tool is present, add a fixed system prompt: view the memory directory before doing anything else, record status and progress as you go, and assume interruption. Exposure then happens at start, not when the model chooses.

## Sources
- notes/items/docs-claude-com-en-docs-agents-and-tools-tool-use-memory-tool.md: the API injects this prompt whenever the memory tool is configured; the vendor default schedule is at start

## History
- 2026-11-17 b74: created from the Claude memory tool docs
