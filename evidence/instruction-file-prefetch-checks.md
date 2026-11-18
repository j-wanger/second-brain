---
name: Check an instruction file with code before a model reviews it
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before the model audits an agent instruction file, plain code records its size and per-section counts, checks that quoted paths and named scripts exist, counts lines duplicated in the README and lockfile contradictions, and reads staleness from git.

## Sources
- notes/items/gh-githubnext-gh-cao-issues-1578.md: the curator workflow's prefetch; its path checks gave false positives (see path-check-flags-all-false)
- sources/repos/githubnext__gh-cao.md: the repo study: token estimate as bytes/4 against a size budget, backticked paths checked for existence, command conflicts across instruction files and lockfiles

## History
- 2026-11-16 b36: created from the AGENTS.md curator issue
- 2026-11-17 b128: Sources line from the Central Agentic Ops repo study
