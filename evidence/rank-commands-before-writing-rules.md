---
name: Write new compaction rules for the commands stored runs show need them
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Before writing output-compaction rules, rank commands from stored runs by how often they fall back to the generic rule and how little the existing rules save, so new rules follow real runs.

## Sources
- notes/items/gh-vincentkoc-tokenjuice.md: tokenjuice's stats and discover commands over stored metadata (unmeasured)

## History
- 2026-11-17 b83: created from tokenjuice
- 2026-11-17 f-b83: moved from learn-the-context-policy to keep-loaded-context-small (verifier b83, log 12670): it picks which fixed, hand-written compaction rules to write, the opposite of learning the policy; beside condense-command-output
- 2026-11-18 b162: Sources line from a second tokenjuice note; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21513): sources/repos/vincentkoc__tokenjuice.md line removed: the item was created from this repository's stats and discover commands over stored records; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
