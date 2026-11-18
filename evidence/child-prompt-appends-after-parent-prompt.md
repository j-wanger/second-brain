---
name: A child's system prompt is the parent's, unchanged, then its own part
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Build a subagent's system prompt by keeping the parent's system prompt unchanged as the opening and placing the per-agent part after it, so every spawn shares a byte-identical, cacheable prefix with the parent session.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/prompts.ts, append mode (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
