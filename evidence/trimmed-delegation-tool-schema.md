---
name: Trimming the delegation tool cut its per-request size about fivefold
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Trimming parent-facing tools cut the delegation tool's schema and description from about 18,700 to 3,300 characters per request and a wait tool's from about 4,500 to 1,100; long child reports now return as a preview plus file path.

## Sources
- sources/repos/nicobailon__pi-subagents.md: CHANGELOG.md; character counts only, no effect on task success reported

## History
- 2026-11-18 b144: created from the pi-subagents repo
