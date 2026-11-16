---
name: Take process launches out of a test's timed window
kind: technique
attached_to:
  - {to: tests-own-their-data, as: technique}
---
When a test bounds wall-clock time around process launches, it measures the operating system, not the code. Measure the platform's launch floor and print it beside flake reports; assert the event instead of elapsed time, or call in-process.

## Sources
- notes/items/gregoryszorc-com-blog-2021-04-06-surprisingly-slow.md: the note's inference from Szorc's launch-cost section (2021 estimates of 10 to 30 ms per Windows launch, not re-measured); one Mac launch floor measured, Windows unmeasured

## History
- 2026-11-16 b24: created from Szorc's Surprisingly Slow
