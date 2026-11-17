---
name: Report the first point where a failing trace leaves a passing one
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
Pair each failing execution trace with the passing trace sharing its longest common prefix, and report the shared lines plus the first differing lines; drop later differences.

## Sources
- notes/items/research-google-pubs-de-flake-your-tests-automatically-locating-root-causes-of-f.md: Flakiness Debugger (Sec. III-B); needs a tracer, 50 runs per test and a capped trace size; C++ and Java, short tests only

## History
- 2026-11-16 b48: created from Google's Flakiness Debugger paper
