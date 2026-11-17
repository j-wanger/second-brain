---
name: A missing-path check on memory notes caught one stale note among many false alarms
status: dropped
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Of 79 memory notes, 11 cited any file path, with 25 cites, 9 resolving; the unresolved ones held one truly stale note, while the rest were placeholders, globs and paths relative to other repositories.

## Sources
- notes/items/github-blog-ai-and-ml-github-copilot-building-an-agentic-memory-system-for-githu.md: the note author's crude resolver on one store, an inferred undercount

## History
- 2026-11-16 b63: created from GitHub's Copilot memory post
- 2026-11-17 f-b63: dropped (verifier b63, log 9859): the 79-note count is the note author's measurement of the owner's own memory store, not a result from the source; it stays in the project's applies line for flag-memories-citing-missing-paths
