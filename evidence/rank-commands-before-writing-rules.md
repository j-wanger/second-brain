---
name: Write new compaction rules for the commands stored runs show need them
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before writing output-compaction rules, rank commands from stored runs by how often they fall back to the generic rule and how little the existing rules save, so new rules follow real runs.

## Sources
- notes/items/gh-vincentkoc-tokenjuice.md: tokenjuice's stats and discover commands over stored metadata (unmeasured)
- sources/repos/vincentkoc__tokenjuice.md: src/core/analysis.ts and analyze-codex-logs.mjs: fallback matches of 200+ raw chars are missing-rule candidates, reducers keeping 0.65+ of 500+ chars are weak; session logs rank commands by output tokens (unmeasured)

## History
- 2026-11-17 b83: created from tokenjuice
- 2026-11-17 f-b83: moved from learn-the-context-policy to keep-loaded-context-small (verifier b83, log 12670): it picks which fixed, hand-written compaction rules to write, the opposite of learning the policy; beside condense-command-output
- 2026-11-18 b162: Sources line from a second tokenjuice note; statement unchanged
