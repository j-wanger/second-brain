---
name: A child inherits tools only through the parent's permission hooks
kind: technique
attached_to:
  - {to: delegation-never-raises-authority, as: technique}
---
Let a child use a parent's tool only through a bridge that runs it in the parent's pipeline, so permission and result hooks still apply; refuse tools that cannot be bridged, and rebuild tool-discovery tools on the child's own allowlist.

## Sources
- sources/repos/championswimmer__pi-subagent-manager.md: src/orch/inherited-tools.ts and runtime.ts (unmeasured)

## History
- 2026-11-17 b118: created from the pi-subagent-manager repo study
