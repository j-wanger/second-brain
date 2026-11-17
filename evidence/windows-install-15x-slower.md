---
name: The same package install took far longer on hosted Windows runners
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
The same 119-package global install took 104-118 s on hosted Windows shards against 7 s on Linux and 9 s on macOS; slow writes to the system drive are the inferred cause.

## Sources
- notes/items/gh-actions-cache.md: one repo's CI run; cause inferred, not tested

## History
- 2026-11-16 b64: created from the actions/cache study
