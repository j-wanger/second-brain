---
name: An out-of-workspace path becomes a permission ask with a hint
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Resolve each file-tool path, symlinks included, against the workspace root; a path outside becomes a permission ask, denied at once when unattended, and a denial is a tool result hinting the nearest inside path with the same trailing components.

## Sources
- sources/repos/skeeto__prospero.md: src/guard.cpp; an outside path is not a harness error; unmeasured

## History
- 2026-11-18 b156: created from the Prospero repo study
