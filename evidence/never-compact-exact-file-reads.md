---
name: "Never compact exact file-content reads"
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Leave exact file-content reads (cat, sed, head, tail, jq) raw whatever their size; compact inventory listings only when standalone, and leave raw anything that executes other commands, such as find -exec.

## Sources
- sources/repos/vincentkoc__tokenjuice.md: docs/spec.md and src/core/inventory-safety.ts; a file read over 4,000 characters stays raw (unmeasured)

## History
- 2026-11-18 b162: created from a second tokenjuice note; output the agent acts on byte for byte is kept whole
- 2026-11-18 f-b162: verifier b162 (log 21510): re-attached from shortened-context-keeps-next-action (a process for judging a context change) to keep-loaded-context-small, beside condense-command-output and leave-output-raw-when-saving-small: exempting exact file reads from compaction is a compaction policy
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
