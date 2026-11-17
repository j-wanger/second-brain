---
name: Most repeat failures on main had passed a near-full pre-merge run
kind: finding
attached_to:
  - {to: flaky-defect-sits-in-the-test, as: evidence+}
---
In one repo's 91 main runs, 4 commits failed twice, one test file each; 3 of them had passed a near-full pre-merge run on the same platform, so the failures depended on where tests ran, not on the change.

## Sources
- notes/items/blog-exe-dev-replace-your-ci.md: one repo; the cause (refs, runner paths, load) is inferred by the note

## History
- 2026-11-16 b64: created from the exe.dev merge-queue post and the note's CI records
