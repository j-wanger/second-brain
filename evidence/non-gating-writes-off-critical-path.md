---
name: Move non-gating writes off the critical path
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
Move writes that gate nothing, such as cache markers, out of the jobs on the critical path into a later job; Linear saved 42 s per PR this way.

## Sources
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Linear's cache-marker job

## History
- 2026-11-16 b39: created from Linear's CI post
