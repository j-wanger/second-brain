---
name: Fit a capped index by longest prefix and name the command for the rest
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Give injected context and a reference index one shared hard cap; when over, keep the longest list prefix that fits by binary search and add a warning stating how many were listed and the command that lists the rest.

## Sources
- sources/repos/Fission-AI__OpenSpec.md: project-config.ts and references.ts, a 50KB cap; the warning is exempt from the size decision so it cannot oscillate; unmeasured

## History
- 2026-11-17 b93: created from the OpenSpec repo study
