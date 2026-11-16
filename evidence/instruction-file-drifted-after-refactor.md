---
name: An agent instruction file went stale after a refactor
kind: finding
attached_to:
  - {to: hand-notes-hold-what-rarely-changes, as: evidence+}
---
After a refactor, a repository's always-loaded agent instruction file held 6 broken references and a false "no test files exist" line while 132 test files existed.

## Sources
- notes/items/gh-githubnext-gh-cao-issues-1578.md: found by a curator bot's audit; one repository

## History
- 2026-11-16 b36: created from the AGENTS.md curator issue
