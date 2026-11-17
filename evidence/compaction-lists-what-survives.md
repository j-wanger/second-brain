---
name: Tell the summarizer what the next window will still hold
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Tell the compaction model its reply replaces the conversation, list exactly what the next window will still carry (system prompt, memory files, recently read files, plan, transcript path), and keep only a pointer for detail that can be fetched again.

## Sources
- notes/items/gh-piebald-ai-claude-code-system-prompts.md: lean compaction variant, shipped beside the default but not the default; no evidence it wins
- sources/repos/Piebald-AI__claude-code-system-prompts.md: the lean summarization variant, read from the repo, lists what survives (instructions, up to five recent files re-read from disk, plan) and keeps pointers for fetchable detail; unmeasured

## History
- 2026-11-16 b60: created from the Claude Code system-prompts corpus study
- 2026-11-17 b102: Sources line from the Claude Code system-prompts archive (repo path)
