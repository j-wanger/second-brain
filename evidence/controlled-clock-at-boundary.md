---
name: Replace time sources at the boundary with a clock the test drives
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
Replace timers, Date, performance, animation frames and idle callbacks with a controlled timer queue, and drive it explicitly (install, fastForward, pauseAt, runFor, setFixedTime), so time-dependent behaviour runs the same every time.

## Sources
- notes/items/gh-microsoft-playwright.md: Playwright injected/src/clock.ts and server/clock.ts

## History
- 2026-11-17 b75: created from Playwright
