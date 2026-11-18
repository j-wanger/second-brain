---
name: Loop finders until K rounds find nothing new, deduplicating against all seen
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
For discovery of unknown size, keep spawning finders until K consecutive rounds return nothing new, rather than a fixed count. Deduplicate against everything seen, not only confirmed findings, or rejected findings reappear every round and the loop never converges.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/workflow/tool-description.ts, guidance in a tool description (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
