---
name: Flag a path in an instruction file that says not when or why to read it
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Find blind references in an agent instruction file with a regex over backticked paths: flag any path or file mention with no clause saying when or why to read it. Proposed, not built.

## Sources
- notes/items/arxiv-org-abs-2606-15828.md: the Blind Reference smell; the note proposes the regex as a deterministic check

## History
- 2026-11-16 b59: created from the AGENTS.md smells paper
