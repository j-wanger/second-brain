---
name: Verify a fix through the signal that detected the failure
kind: technique
attached_to:
  - {to: run-the-change-to-verify, as: technique}
---
After a fix, re-run the original failing path or re-check the exact signal that detected the incident, never a proxy, at three points (half, full and double the expected resolution window), not in a polling loop.

## Sources
- sources/repos/anthropics__oncall-kit.md: skills/triage/SKILL.md: verify through the same door the failure came in; three checks, not a polling loop; escalate per the routing tree if the window blows

## History
- 2026-11-17 b114: created from the oncall-kit repo study
