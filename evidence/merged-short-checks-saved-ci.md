---
name: Merging short checks that each paid setup saved CI minutes
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Combining seven short checks, each paying boot, checkout and install, into two jobs saved 11.8% of CI minutes.

## Sources
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Linear's batching change
- notes/items/linear-app-now-ci-bottleneck-reworked.md: the same change, reported as 11.8% of CI usage

## History
- 2026-11-16 b39: created from Linear's CI post
- 2026-11-16 b39: Sources line added from the second Linear note
