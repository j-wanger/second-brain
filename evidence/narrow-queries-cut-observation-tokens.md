---
name: Narrow queries cost far less than a full page snapshot
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
On one page, a find, observe and assert loop cost about 100 tokens against about 7,300 for a full accessibility snapshot; full tree against full tree, the gap was only about 1.8×.

## Sources
- sources/repos/reticlehq__reticle.md: docs/token-efficiency.md; one page, characters/4 proxy, tool-output tokens only, called directional by the authors

## History
- 2026-11-18 b152: created from the Reticle repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): narrow query tools vs full snapshot output
