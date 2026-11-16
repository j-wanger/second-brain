---
name: Shard tests by measured duration, and split the largest files
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
Assign test files to shards by their measured duration rather than file count, and split the largest files, so the slowest shard nears the mean.

## Sources
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Linear split large files because Vitest shards by file count; the note proposes longest-first assignment from recorded per-file seconds

## History
- 2026-11-16 b39: created from Linear's CI post
