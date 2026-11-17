---
name: Hosted Windows runner speed scaled poorly with cores and swung between days
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
On hosted runners, 8-core Windows ran only 2 times faster than 2-core while Linux ran about 4 times faster; one 5-minute job took over an hour, ran fast for a day, then slowed again.

## Sources
- notes/items/gh-actions-runner-images-issues-7320.md: single user reports each

## History
- 2026-11-16 b64: created from runner-images issue 7320
