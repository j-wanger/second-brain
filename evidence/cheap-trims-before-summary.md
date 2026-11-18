---
name: Try cheap trims before a model summary
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
On overflow, prune old tool output, then clear old reasoning, re-estimating live tokens after each; summarize with a model only if still over. The chars/4 estimate misses prompt and schema overhead, so it counts as resolved only below 0.85.

## Sources
- sources/repos/aisa-group__compaction.md: OpenCode research fork; prune, then clearThinking, then full compaction; unmeasured

## History
- 2026-11-17 b111: created from the aisa-group compaction fork repo study
