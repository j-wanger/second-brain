---
name: The wake script prints a memory map, not the memory
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
At wake, print only identity files and a memory map: file counts per folder, the newest 8 dated files, undistilled raw files, the last tending date. The agent reads files a conversation reaches, so waking cost stays flat.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD memory-agent wake-template.py (RECENT_COUNT = 8); unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
