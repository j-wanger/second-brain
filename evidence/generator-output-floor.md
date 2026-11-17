---
name: A generator refuses output far smaller than expected
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A generator of a committed data table refuses to write when its output covers fewer than a floor of entries (1,000 paths), so a truncated or broken run cannot replace the table.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-scripts-runner-node-ts.md: Bun's update-test-durations script, a median of five builds (read in code)

## History
- 2026-11-16 b46: created from Bun's runner script
