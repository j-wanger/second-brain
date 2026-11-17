---
name: Tell the summarizer what the next window will still hold
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Tell the compaction model its reply replaces the conversation, list exactly what the next window will still carry (system prompt, memory files, recently read files, plan, transcript path), and keep only a pointer for detail that can be fetched again.

## Sources
- notes/items/gh-piebald-ai-claude-code-system-prompts.md: lean compaction variant, shipped beside the default but not the default; no evidence it wins

## History
- 2026-11-16 b60: created from the Claude Code system-prompts corpus study
