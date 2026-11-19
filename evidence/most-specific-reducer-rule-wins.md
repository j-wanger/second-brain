---
name: "When several output rules match, the most specific wins"
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
When several output-compaction rules match a command, pick the most specific by a weighted score of its match clauses (argv0 x100, git subcommands x60, argv includes x40), using the generic fallback only when no specific rule matches.

## Sources
- sources/repos/vincentkoc__tokenjuice.md: src/core/classify.ts (unmeasured)

## History
- 2026-11-18 b162: created from a second tokenjuice note
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
