---
name: A comparison hook missing its reference passed every run
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A stop hook comparing an agent's binary with a stored gold binary hit its fail-open clause on every run, because the gold path was never populated at image build, so the verification became a pass-through.

## Sources
- sources/repos/OpenHands__benchmarks.md: programbench check_reference_diffs.sh header comment ("gold binary missing; cannot compare; allowing stop")

## History
- 2026-11-17 b100: created from the OpenHands benchmarks repo study
