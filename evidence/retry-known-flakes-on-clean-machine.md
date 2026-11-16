---
name: Retry only known flakes, after the suite, on a clean machine
aliases: [late clean retry, separate machine-failure retries]
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry only known flakes, after the suite ends, on a clean machine: an immediate retry repeats a neighbour or disk cause, and blanket retries slow detection of real breaks. Keep machine-failure retries a separate capped layer.

## Sources
- notes/items/mill-build-org-blog-4-flaky-tests-html.md: Li Haoyi; one retry turns a 1% flake into 0.01%; Dropbox Changes caps machine retries at 6 steps and 2 machines per job

## History
- 2026-11-16 b7: created from Li Haoyi's flaky tests post
