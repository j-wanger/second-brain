---
name: Use an exact cache key that pins the dependency tree, with no prefix fallback
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Key the cache on what fixes its contents (OS, runtime major, pinned dependency tree) and use no prefix restore keys, since a prefix match restores a different tree for the tool to repair.

## Sources
- notes/items/gh-actions-cache.md: the note's recommendation; untested

## History
- 2026-11-16 b64: created from the actions/cache study
