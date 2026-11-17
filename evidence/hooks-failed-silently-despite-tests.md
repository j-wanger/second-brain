---
name: Hooks failed silently despite a test suite twice the code's size
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
---
A hook-based skill with about 28,000 lines of tests still shipped silent failures: its stop hook never fired on macOS or Linux, a nudge reached the user instead of the model, and slow hooks timed out and dropped the plan.

## Sources
- notes/items/gh-othmanadi-planning-with-files.md: planning-with-files changelog v3.8.0, v3.16.0, v3.17.0

## History
- 2026-11-16 b62: created, from the planning-with-files repo's changelog
