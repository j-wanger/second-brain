---
name: Select affected tests by walking reverse dependencies from the change
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
From the changed files, walk declared build dependencies in reverse to find the affected test targets, and run each affected target once per batch, at its latest affecting change.

## Sources
- notes/items/doi-org-10-1109-icse-seip-2017-16.md: Google TAP's selection baseline, Section II; misses dependencies the build files do not declare

## History
- 2026-11-16 b35: created from the TAP paper
