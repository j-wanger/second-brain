---
name: Move an over-long chat to a seeded session when its cache is cold
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
At a turn's start, move a chat over 400,000 tokens, or over 200,000 once a cache life (300 s) has passed, to a new session seeded with a trim note, ledger snapshot and recent text, with no model call.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: context_cap.py; the trim note points to tools that search and read the old transcript; a damping margin stops repeat trims (unmeasured)

## History
- 2026-11-18 b135: created from the KiroCrew repo study
