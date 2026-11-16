---
name: "Score the first attempt only, and run identical twins to measure noise"
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
  - {to: small-gaps-need-intervals, as: technique}
---
In a reviewer benchmark, a hit needs file, line, kind and a listed word to match; precision is reported as bounds over unresolved findings; identical twin runs measure noise; only the first attempt is scored.

## Sources
- notes/items/gh-openqodex-openqodex.md: one vendor's benchmark rules; read, not run

## History
- 2026-11-16 b14: created from OpenQodex
