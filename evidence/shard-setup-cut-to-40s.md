---
name: Base image, filtered install and schema snapshot cut shard setup to 40 s
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
A base image, a filtered package install and a schema snapshot in place of migration replay cut setup per test shard from 110-140 s to about 40 s.

## Sources
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Linear's setup changes; the filtered install alone went from 44-73 s to 16-18 s

## History
- 2026-11-16 b39: created from Linear's CI post
