---
name: Open the summarizer prompt with a no-tool-calls guard
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Prefix the compaction prompt with an instruction not to call tools, because a tool call wastes the summarizer's only turn.

## Sources
- notes/items/gh-piebald-ai-claude-code-system-prompts.md: summarization no-tools guard prompt; unmeasured

## History
- 2026-11-16 b60: created from the Claude Code system-prompts corpus study
