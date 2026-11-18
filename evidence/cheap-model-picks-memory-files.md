---
name: A cheap side query picks memory files from a manifest
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
A cheap model reads a manifest of memory files (type, filename, date, description) and picks at most 5; each file is capped at 4096 bytes, injection at 60 KB per session, and files already surfaced are skipped.

## Sources
- sources/repos/opendev-to__opendev.md: attachments/collectors/memory.rs and memory_selector.rs (unmeasured)

## History
- 2026-11-18 b147: created from the OpenDev repo study
