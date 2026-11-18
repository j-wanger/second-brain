---
name: Split request cost by section and count waste patterns
kind: technique
attached_to:
  - {to: score-process-from-the-log, as: technique}
---
Split each model request's cost by billing class and by content section, and count six waste patterns, such as cache writes never read, schemas of tools never called and tool results sent again; a pattern signals waste but proves none.

## Sources
- sources/repos/garrytan__g-harness-evals.md: scripts/waterfall/mine.ts and docs/token-waterfall

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
