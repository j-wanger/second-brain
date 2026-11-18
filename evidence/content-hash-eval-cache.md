---
name: Key each evaluation by a hash of the candidate and reuse it
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Store each evaluation under a content hash of the candidate and read it before re-running, so identical variants are scored once and a re-run can be checked against the stored result.

## Sources
- notes/items/arxiv-org-abs-2506-02049.md: EvoGit stores eval results as git notes keyed by commit hash and skips re-evaluation when a note exists
- sources/repos/BillHuang2001__evogit.md: api.py reads a commit's git note before evaluating; notes and branches are pushed and fetched, so hosts coordinate only through the repository
- sources/repos/sentient-agi__EvoSkill.md: src/cache/run_cache.py hashes only behavior files (skills, prompt) with question, SDK and model, excluding mutable metadata such as scores

## History
- 2026-11-17 b76: created from EvoGit
- 2026-11-17 f-b76: moved from search-from-an-archive to bind-check-to-hash (verifier b76, log 11694): a hash-keyed result cache binds and reuses results by hash
- 2026-11-17 b89: Sources line from the evogit repo note
- 2026-11-18 b155: Sources line from the EvoSkill repo study
