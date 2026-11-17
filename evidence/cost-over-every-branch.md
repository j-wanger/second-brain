---
name: Sum cost over every branch, show only the kept path
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
When converting a branching session log, walk back from the last entry to get the kept branch for the trajectory, but sum usage over every entry, including abandoned branches, so cost covers all model calls.

## Sources
- notes/items/harborframework-com-docs-trajectory-format.md: Harbor's pi adapter, branch walk through parentId and a separate accounting function

## History
- 2026-11-17 b78: created from Harbor's ATIF
