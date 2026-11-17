---
name: Flag a change that edits one copy of a clone group
kind: technique
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: technique}
---
Detect clone groups on the base side; flag a change that edits one copy of a group and leaves its sibling copies untouched, since the same fix may be needed in each.

## Sources
- notes/items/gh-fallow-rs-fallow.md: the diverged-clone-sibling diff-risk rule in clones.rs (unmeasured)

## History
- 2026-11-16 b57: created from fallow
