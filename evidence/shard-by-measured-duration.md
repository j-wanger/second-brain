---
name: Split the largest test files when shards go by file count
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
When the test runner shards by file count rather than duration, split the largest test files, so the slowest shard nears the mean.

## Sources
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Linear split large files because Vitest shards by file count; the note proposes longest-first assignment from recorded per-file seconds
- notes/items/gh-oven-sh-bun-blob-main-scripts-runner-node-ts.md: Bun bin-packs files longest first by committed per-platform median durations, so every shard computes the same split; a new file costs its siblings' mean

## History
- 2026-11-16 b39: created from Linear's CI post
- 2026-11-16 b46: Sources line from Bun's runner script
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Linear split large files because Vitest shards by file count, then went from 3 to 8 shards

## History
- 2026-11-16 b39: created from Linear's CI post
- 2026-11-16 f-b39: statement limited to what Linear did (verifier b39, log 5483): longest-first assignment from recorded seconds is the note author's proposal, moved to the a project applies line
