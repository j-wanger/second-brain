---
name: A self-test fails when fewer assertions ran than it should
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Give a validator's self-test known-bad fixtures and a floor set to the exact number of assertions they run, 113 here, so a truncated self-test cannot print success; dropping one must be a deliberate edit.

## Sources
- sources/repos/trailofbits__skills.md: .github/scripts/validate_plugin_metadata.py SELF_TEST_MINIMUM; the contamination checker likewise errors when it has nothing to inspect (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
