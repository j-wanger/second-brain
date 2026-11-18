---
name: Truncate each tool's output from the end that matters
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Truncate output per tool before it enters context, keeping the end that matters: shell keeps the tail (8000 characters), file reads the head (15000), search 10000, errors 2000, with a marker saying what was shown.

## Sources
- sources/repos/opendev-to__opendev.md: tools-core sanitizer.rs; spill-to-file code exists but the registry never sets an overflow directory (unmeasured)

## History
- 2026-11-18 b147: created from the OpenDev repo study
