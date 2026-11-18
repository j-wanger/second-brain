---
name: Cap an inlined diff by whole file sections and name the rest
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When an inlined diff exceeds its cap, keep as many whole file sections as fit, in file order, never cutting mid-file, then add a trailer naming every other file with its line counts.

## Sources
- sources/repos/VirtusLab__orca.md: BoundedDiff.scala caps a review diff at 128 KiB, so no reviewer judges a fragment as the whole; unmeasured

## History
- 2026-11-17 f-b108: created (verifier b108, log 15412): the repo shares only the naming step with list-what-was-cut, not its dropped context lines or largest-first packing
