---
name: Cache writes and reads were most of a coding agent's bill
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
In paired coding-agent runs, cache writes plus cache reads were about 80% of the billed cost, so token counts that ignore the cache split say little about dollars.

## Sources
- notes/items/arxiv-org-abs-2607-12161.md: Section 6; Claude Code with Anthropic pricing
- sources/repos/VirtusLab__orca.md: one failed baseline run cost $44.64: cache writes 46%, cache reads 40%, output 14%, with caching already on; run-to-run noise exceeds most savings

## History
- 2026-11-16 b18: created from Token Reduction Is Not Cost Reduction
- 2026-11-17 b108: Sources line from the Orca repo
