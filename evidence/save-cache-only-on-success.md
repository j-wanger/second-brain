---
name: Save a cache entry only when the job succeeded
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Save the cache in a post step only when the job succeeded, and skip saving after an exact hit, since entries are immutable.

## Sources
- notes/items/gh-actions-cache.md: action.yml post-if success(); saveImpl.ts

## History
- 2026-11-16 b64: created from the actions/cache study
