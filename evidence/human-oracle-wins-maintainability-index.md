---
name: Agent code beat human code on lint but lost on maintainability index
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Across 100 long-range repository changes, 15 of 20 models beat the human reference on Pylint, but all 20 lost to it on the maintainability index.

## Sources
- notes/items/arxiv-org-abs-2603-03823.md: SWE-CI section 4; the index is static and may reflect patch size

## History
- 2026-11-16 b50: created from SWE-CI
