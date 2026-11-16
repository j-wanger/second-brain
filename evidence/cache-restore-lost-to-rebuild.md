---
name: A dependency cache restore lost to a fresh install
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Restoring a cached dependency folder took 28 s against 7.5 s to reinstall, so the cache was dropped: an optimization must be timed against the step it replaces.

## Sources
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Linear's node_modules cache, after the install was filtered
- notes/items/linear-app-now-ci-bottleneck-reworked.md: the same measurement, restore 28 s against 7.5 s to reinstall

## History
- 2026-11-16 b39: created from Linear's CI post
- 2026-11-16 b39: Sources line added from the second Linear note
