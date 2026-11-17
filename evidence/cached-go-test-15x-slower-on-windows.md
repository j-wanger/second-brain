---
name: A fully cached test run took about 15 times longer on hosted Windows
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
A fully cached go test, using only CPU and disk, took 8 s on Ubuntu, 9 s on macOS and 120+ s on hosted windows-2022, about 15 times slower; the provider named no cause and closed the issue.

## Sources
- notes/items/gh-actions-runner-images-issues-7320.md: one maintainer's measurement; no cause established

## History
- 2026-11-16 b64: created from runner-images issue 7320
