---
name: Check for headroom before a powered run
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Before the powered run of a preregistered experiment, run a headroom check; if it finds no room to improve, stop the run and report the null.

## Sources
- notes/items/gh-veriker-admit-only-what-rederives.md: one of the repo's experiments was stopped this way and kept as a null

## History
- 2026-11-16 b15: created from veriker admit-only-what-rederives
