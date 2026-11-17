---
name: A missing-path check on memory notes caught one stale note among many false alarms
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Of 79 memory notes, 11 cited any file path, with 25 cites, 9 resolving; the unresolved ones held one truly stale note, while the rest were placeholders, globs and paths relative to other repositories.

## Sources
- notes/items/github-blog-ai-and-ml-github-copilot-building-an-agentic-memory-system-for-githu.md: the note author's crude resolver on one store, an inferred undercount

## History
- 2026-11-16 b63: created from GitHub's Copilot memory post
