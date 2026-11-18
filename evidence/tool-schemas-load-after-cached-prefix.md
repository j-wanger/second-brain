---
name: Load found tool schemas after the cached prefix
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
With tool search on, send the model only a search tool and a call tool, so schemas it finds arrive in tool results after the cached prefix and loading one does not break the cache.

## Sources
- sources/repos/garrytan__g-harness-evals.md: harnesses/harness-zero README and zero.ts

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
