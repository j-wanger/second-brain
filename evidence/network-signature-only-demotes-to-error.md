---
name: A network-failure signature can only turn a flag into ERROR
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
After a reference run scores badly, scan its output for runtime network-failure signatures and turn the flag into ERROR, never CLEAN; leave out 'Connection refused' and 'timed out', which healthy test suites produce on purpose.

## Sources
- sources/repos/bugyal__skeptic.md: internal/check/network.go, decision D16; unmeasured

## History
- 2026-11-17 b117: created from the skeptic repo study
