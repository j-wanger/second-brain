---
name: Prompt a file-reading discipline
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Tell the agent to check a file's length with wc -l first, read it in 100-line chunks, use rg to find line numbers, and run at most 5 parallel bash calls.

## Sources
- notes/items/arxiv-org-abs-2603-17829.md: system_prompt.j2; unmeasured on its own

## History
- 2026-11-16 b58: created from CodeScout (arXiv 2603.17829)
