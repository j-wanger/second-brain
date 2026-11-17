---
merged_into: rename-aside-failed-until-retried
name: A short rename retry cleared a Windows cleanup flake its fallback caused
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Parallel cache cleanup failed 3 of 10 Windows runs; in 40 rounds, rename-aside failed with EPERM 15 times, and 10 such delete fallbacks threw ENOTEMPTY. Retrying the rename on lock codes passed 10 of 10 and 60 of 60.

## Sources
- notes/items/gh-vitest-dev-vitest-issues-11901.md: one reporter, one machine, Node 24.16; the rename always succeeded on its second try; issue still open

## History
- 2026-11-17 b78: created from Vitest issue 11901
- 2026-11-17 m-b75: merged into rename-aside-failed-until-retried (b77, the same Vitest issue 11901 result read through the VS Code note)
