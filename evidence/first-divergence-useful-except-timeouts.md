---
name: First-divergence reports were mostly useful, except on time-limit kills
kind: finding
attached_to:
  - {to: label-first-unrecoverable-step, as: evidence+}
---
First-divergence reports were judged useful for 68 of 83 already-fixed flaky-test issues (82%); 11 of the 15 useless ones were tests killed by a time limit, where the divergence point was effectively random.

## Sources
- notes/items/research-google-pubs-de-flake-your-tests-automatically-locating-root-causes-of-f.md: pre-selected, already-fixed, short tests; two judges disagreed on 7; the 428 projects are a later adoption count, not this sample

## History
- 2026-11-16 b48: created from Google's Flakiness Debugger paper
