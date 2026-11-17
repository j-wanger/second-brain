---
name: Compaction saves the evicted messages where the agent can re-read them
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Compact at 85% of the window keeping the last 10%, after a cheaper first stage that truncates old tool-call arguments; save evicted messages as a file the agent can re-read.

## Sources
- notes/items/gh-langchain-ai-deepagents.md: middleware/summarization.py; unmeasured

## History
- 2026-11-16 b60: created from the Deep Agents repo study
