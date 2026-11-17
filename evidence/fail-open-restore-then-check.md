---
name: Let a cache restore fail open into a miss, then check the result
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Turn every non-validation restore error into a warning and a cache miss, since a miss only costs time, and follow the restore with a deterministic check of what was restored.

## Sources
- notes/items/gh-actions-cache.md: the toolkit's restore turns errors into misses; the follow-up check is the note's recommendation

## History
- 2026-11-16 b64: created from the actions/cache study
