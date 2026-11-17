---
name: Give each map doc routing front matter and lint it
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
  - {to: check-agent-config-in-code, as: technique}
---
Give each index document front matter saying what it holds and when to read it (description, read_if), and lint for missing or empty fields and for shared docs that name private paths.

## Sources
- notes/items/liao-gg-blog-agents-dont-need-memory.md: packages/helper/src/lint.ts; the catalog's prose Read If lines are not linted
- sources/repos/aerovato__operator-memory.md: packages/core/src/memory/frontmatter.ts; the preamble lists each index's description and read_if and tells the agent to fix invalid front matter

## History
- 2026-11-16 b61: created from Liao's agent-memory post
- 2026-11-17 b110: Sources line from the operator-memory repo study
