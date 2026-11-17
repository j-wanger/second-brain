---
name: One untested input type let 25 wrong patches pass
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On one benchmark instance whose tests used only string passwords, 25 patches omitting a required str() conversion passed the original tests; one augmented test passing non-string input made all 25 fail.

## Sources
- sources/repos/OpenAgentEval__SWE-ABS.md: README, django__django-10973; a single motivating instance

## History
- 2026-11-17 b100: created from the SWE-ABS repo study
