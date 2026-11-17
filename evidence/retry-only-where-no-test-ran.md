---
name: Retry infrastructure errors only where no test ran
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry automatically only spawn errors such as EBUSY and UNKNOWN, up to five times with growing waits; no test ran, so the retry forgives nothing about the test.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-scripts-runner-node-ts.md: Bun's spawnWithTimeout; folder removal also retries because the OS may still hold the executable

## History
- 2026-11-16 b46: created from Bun's runner script
