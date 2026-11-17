---
name: Flag memories whose cited paths no longer exist
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
At query time, check whether each file path a returned memory cites still exists and print a stale count; this catches only a missing location, not content drift, which needs a model to read the code.

## Sources
- notes/items/github-blog-ai-and-ml-github-copilot-building-an-agentic-memory-system-for-githu.md: the note's proposal from Copilot's citation check; needs absolute or repository-qualified paths

## History
- 2026-11-16 b63: created from GitHub's Copilot memory post
