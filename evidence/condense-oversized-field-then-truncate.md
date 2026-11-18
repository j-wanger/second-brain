---
name: Condense an oversized field once, then fall back to truncation
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Hand an oversized tool field to one bounded model pass that rewrites it to fit (one attempt, a wall-clock timeout); any failure, including output still too long or cut off, falls back to head and tail truncation.

## Sources
- sources/repos/thedotmack__claude-mem.md: src/services/worker/field-optimizer.ts; an observation is degraded rather than lost (unmeasured)

## History
- 2026-11-18 b159: created from the claude-mem repo study
