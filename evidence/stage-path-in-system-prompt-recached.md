---
name: A per-stage path in the system prompt re-cached a whole run
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
A child resumed for each stage with a new output path in its system prompt re-sent its whole conversation uncached; one staged run re-cached about 1.65M tokens until the path moved to the task message.

## Sources
- sources/repos/nicobailon__pi-subagents.md: CHANGELOG.md; one staged run, through pi-claude-bridge

## History
- 2026-11-18 b144: created from the pi-subagents repo
