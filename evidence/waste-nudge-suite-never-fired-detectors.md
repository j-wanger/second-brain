---
name: A waste-nudge batch never fired its detectors because the suite lacked their call patterns
kind: finding
attached_to:
  - {to: require-the-arm-fired, as: evidence+}
---
In one pi-warden waste-nudge batch (8 tasks, 2 runs per arm), none of the four detectors fired: the short tasks (3–17 turns) lacked the call shapes they target, and one task (w7) supplied most of the token and turn gap.

## Sources
- sources/repos/DevMortimer__pi-warden.md: eval/reports/2026-09-26-waste-nudges README; the authors read the arm as untested and name a suite with paging, polling and slow checks as what would test the detectors

## History
- 2026-11-24 b182: created from the pi-warden repo study, item 29
