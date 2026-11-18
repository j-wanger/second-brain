---
name: "Never compact exact file-content reads"
kind: technique
attached_to:
  - {to: shortened-context-keeps-next-action, as: technique}
---
Leave exact file-content reads (cat, sed, head, tail, jq) raw whatever their size; compact inventory listings only when standalone, and leave raw anything that executes other commands, such as find -exec.

## Sources
- sources/repos/vincentkoc__tokenjuice.md: docs/spec.md and src/core/inventory-safety.ts; a file read over 4,000 characters stays raw (unmeasured)

## History
- 2026-11-18 b162: created from a second tokenjuice note; output the agent acts on byte for byte is kept whole
