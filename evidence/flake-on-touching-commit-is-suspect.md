---
name: A test that first flakes on a commit that changed its code is a breakage suspect
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When a test first flakes on a commit that changed it or code it spawns, label it a breakage candidate rather than a flake, since a green rerun can hide a race the change added.

## Sources
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: the note's inference; about 10 lines on data CI already has

## History
- 2026-11-16 b44: created from Dropbox's Athena post; a green rerun alone does not settle the cause
