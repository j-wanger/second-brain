---
name: "Reintroduce real past bugs by reversing historical fixes"
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Have a model reverse a real historical pull request's diff against today's code, so the planted bug is one the project really had.

## Sources
- notes/items/gh-swe-bench-swe-smith.md: SWE-smith bug_gen/mirror/

## History
- 2026-11-16 b28: created, from the SWE-smith repo
