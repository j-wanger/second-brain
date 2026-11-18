---
name: Prune tool output only once the cache has gone cold
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Prune old tool output only after the prompt cache's time to live has expired, and only when the cut removes enough to pay for the new cache write, since clearing invalidates the cache from the first cleared result.

## Sources
- sources/repos/openclaw__openclaw.md: docs/concepts/session-pruning.md, cache-ttl mode with clear_at_least (unmeasured)

## History
- 2026-11-18 b147: created from the OpenClaw repo study
