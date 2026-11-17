---
name: Write new compaction rules for the commands stored runs show need them
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before writing output-compaction rules, rank commands from stored runs by how often they fall back to the generic rule and how little the existing rules save, so new rules follow real runs.

## Sources
- notes/items/gh-vincentkoc-tokenjuice.md: tokenjuice's stats and discover commands over stored metadata (unmeasured)

## History
- 2026-11-17 b83: created from tokenjuice
- 2026-11-17 f-b83: moved from learn-the-context-policy to keep-loaded-context-small (verifier b83, log 12670): it picks which fixed, hand-written compaction rules to write, the opposite of learning the policy; beside condense-command-output
