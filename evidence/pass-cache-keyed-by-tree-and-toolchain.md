---
name: Cache a check pass by tree hash and toolchain fingerprint
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Key a cached check pass by the tree hash plus a hash of the check command, preflight, environment list, upstream ref and the preflight's tool-version output, so a toolchain change misses the cache. Never cache the preflight itself.

## Sources
- notes/items/gh-capeofgoodcode-prepush-ci.md: pass_cache.py; a pass is a parentless commit under a results ref, expiring after 30 days; read, not run
- notes/items/gh-winnin-farol.md: helper output keyed by tool version, helper hash and git tree SHA; Go analysis fell from 7.5 s to 0.8 s
- sources/repos/CapeOfGoodCode__prepush-ci.md: the repo again; README says a retried push, amended message or squash of the same tree does not rerun the check

## History
- 2026-11-16 b36: created from prepush-ci
- 2026-11-17 b85: Sources line from farol
- 2026-11-17 b90: Sources line from the prepush-ci repo
