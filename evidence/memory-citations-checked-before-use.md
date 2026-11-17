---
name: Check a memory's citations before using it
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Each memory cites its origin: code locations for repository facts, the user's own words for preferences. Before use, the agent checks the citations against the current branch. The check is model judgment, so firm rules stay in instructions instead.

## Sources
- notes/items/docs-github-com-en-copilot-concepts-agents-copilot-memory.md: Copilot Memory record format and read path
- notes/items/github-blog-ai-and-ml-github-copilot-building-an-agentic-memory-system-for-githu.md: the engineering post: subject, fact, citations, reason; a contradicted or dangling citation leads to a stored correction, a confirmed one is re-stored to refresh its timestamp; the doc calls the check a judgment, not a guarantee

## History
- 2026-11-16 b31: created from the Copilot Memory docs
- 2026-11-16 b63: Sources line from GitHub's Copilot memory post
