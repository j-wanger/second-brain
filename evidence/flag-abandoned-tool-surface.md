---
name: Flag an arm whose declared tools were never called as invalid, not null
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
---
Compare each arm's declared tools with the tools each trial called; flag a surface with zero calls as abandoned, so an ignored tool is read as an invalid comparison, not a null effect. Flag only trials that ran.

## Sources
- sources/repos/sjarmak__codeprobe.md: src/codeprobe/core/tool_surface_audit.py; crashes and uncaptured usage get an explicit non-abandonment reason (unmeasured)

## History
- 2026-11-18 b155: created from the codeprobe repo study
