---
name: A child's nesting limit can only tighten its parent's
kind: technique
attached_to:
  - {to: delegation-never-raises-authority, as: technique}
---
Children get no delegation tool by default, nesting defaults to 2 levels, and an agent's own depth limit is combined with its parent's by taking the minimum, so a child can only tighten it; deeper calls are blocked.

## Sources
- sources/repos/nicobailon__pi-subagents.md: src/shared/types.ts, docs/workflows.md (unmeasured)

## History
- 2026-11-18 b144: created from the pi-subagents repo
