---
name: Reproduce a flake under load before and after the fix
aliases: [load reproduction, flake fix acceptance]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Reproduce a flake under load before fixing it (96 copies on 32 cores, or CPU caps of 25%, 12% and 6%), then show the count drop: one test went from 14 failures in 288 runs to 0 in 1,152.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-test-flaky-tests-txt.md: Bun's fix lanes; one test reported

## History
- 2026-11-16 b8: created from Bun's flaky-tests list
