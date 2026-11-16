---
name: Cache a check pass by tree hash and toolchain fingerprint
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Key a cached check pass by the tree hash plus a hash of the check command, preflight, environment list, upstream ref and the preflight's tool-version output, so a toolchain change misses the cache. Never cache the preflight itself.

## Sources
- notes/items/gh-capeofgoodcode-prepush-ci.md: pass_cache.py; a pass is a parentless commit under a results ref, expiring after 30 days; read, not run

## History
- 2026-11-16 b36: created from prepush-ci
