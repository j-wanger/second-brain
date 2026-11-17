---
name: Say a cleared tool result is unavailable; never guess it
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
For tool results already cleared from context, the summarizer states only that the call was made, may have had effects and its output is not available, and never guesses the content.

## Sources
- notes/items/gh-piebald-ai-claude-code-system-prompts.md: omitted-tool-result handling prompt; unmeasured
- sources/repos/Piebald-AI__claude-code-system-prompts.md: the same omitted-tool-result prompt, read from the repo; unmeasured

## History
- 2026-11-16 b60: created from the Claude Code system-prompts corpus study
- 2026-11-17 b102: Sources line from the Claude Code system-prompts archive (repo path)
