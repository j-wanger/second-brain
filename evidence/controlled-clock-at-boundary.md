---
name: Replace time sources at the boundary with a clock the test drives
kind: technique
attached_to:
  - {to: wait-on-the-condition-not-time, as: technique}
---
Replace timers, Date, performance, animation frames and idle callbacks with a controlled timer queue, and drive it explicitly (install, fastForward, pauseAt, runFor, setFixedTime), so time-dependent behaviour runs the same every time.

## Sources
- notes/items/gh-microsoft-playwright.md: Playwright injected/src/clock.ts and server/clock.ts
- notes/items/gh-sinonjs-fake-timers.md: createClock owns virtual time moved only by tick, next or runAll; withGlobal injects a clock without hijacking globals; the note keeps fakes inside the test process, never the grader's timestamps and timeouts

## History
- 2026-11-17 b75: created from Playwright
- 2026-11-17 b80: Sources line from sinonjs/fake-timers
