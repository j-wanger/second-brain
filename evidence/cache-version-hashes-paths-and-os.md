---
name: Put paths, compression and OS into the cache identity
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Hash the cached path list, the compression method and an OS marker into the cache version, so a change in any of them gives a miss, never a wrong restore.

## Sources
- notes/items/gh-actions-cache.md: getCacheVersion in the actions/cache toolkit

## History
- 2026-11-16 b64: created from the actions/cache study
