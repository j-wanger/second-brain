---
name: Trace each action with state snapshots before and after
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Record each action with a snapshot of the state before and after it, plus network and console output, so a viewer can replay the chain of events behind a result.

## Sources
- notes/items/gh-microsoft-playwright.md: Playwright trace/recorder/tracing.ts and snapshotter.ts (DOM snapshots)

## History
- 2026-11-17 b75: created from Playwright
