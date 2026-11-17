---
name: Have the reviewer name the assumptions a change relaxes
kind: technique
attached_to:
  - {to: diff-only-review-misses-outside-knowledge, as: technique}
---
Have the reviewer name the assumptions the change relaxes (a value now possibly absent, a set no longer bounded, an order or uniqueness no longer guaranteed), then read the code that still relies on each.

## Sources
- sources/repos/VirtusLab__orca.md: initial-review.md prompt (unmeasured)

## History
- 2026-11-17 b108: created from the Orca repo
