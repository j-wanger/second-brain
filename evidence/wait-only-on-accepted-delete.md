---
name: Wait only for an accepted delete; let a refused one fail at once
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
After a delete call succeeds, poll with doubling sleeps, about 1 s in all, until the name is gone; a delete that raised is never retried. This separates a slow handle release from a live holder.

## Sources
- notes/items/gh-python-cpython-blob-main-lib-test-support-os-helper-py.md: CPython's _waitfor, added after indexers, antivirus and watchers held handles on Windows buildbots; the only measurement is the author saying one iteration usually sufficed

## History
- 2026-11-16 b23: created from CPython os_helper
