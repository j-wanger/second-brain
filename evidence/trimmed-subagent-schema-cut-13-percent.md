---
name: Trimming a subagent tool's schema cut 13% of its per-turn tokens
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Removing an internal-only field from a subagent tool's model-facing schema, a redundant section from its description and long bullets cut per-turn token cost by about 166 tokens (13%).

## Sources
- sources/repos/nicobailon__pi-subagents.md: CHANGELOG; token saving only, no effect on task quality reported (the case to avoid is the verbose schema)

## History
- 2026-11-23 b178: created from the pi-subagents repo study (removal lens)
