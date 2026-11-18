---
name: Nested delegation is off by default, allowlisted and depth-capped
kind: technique
attached_to:
  - {to: delegation-never-raises-authority, as: technique}
---
Keep nested delegation off by default, allow only listed child agents, and cap depth at 2, where an agent gets no nested tools. A child runs with its own tools, so delegating grants their union.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/nested-tools.ts, src/agent-runner.ts and README.md; the parent's restrictions are not inherited, so the allowlist is the privilege boundary (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
