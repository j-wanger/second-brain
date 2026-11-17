---
name: Run model-written code only in an OS sandbox, with no host fallback
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Execute model-written code nodes only in a fresh OS sandbox process with fixed limits (65536-byte source, 5 s wall, 2 CPU s, 512 MiB); if the sandbox is unavailable, do not fall back to running on the host.

## Sources
- sources/repos/TianyuCodings__JevHarness.md: auto_jev/python_nodes.py, macOS sandbox-exec; unmeasured

## History
- 2026-11-17 b106: created from the JevHarness repo study
