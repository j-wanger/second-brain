---
name: A stall watchdog logged no warning while issued commands never ran
kind: finding
attached_to:
  - {to: stall-detector-outside-the-loop, as: evidence+}
  - {to: no-silent-failure, as: evidence+}
---
In one incident the service journal held 611 lines for the affected unit and zero stall warnings, while the commands issued in that window were never executed.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: tool-stall-watchdog-placement.md; one incident

## History
- 2026-11-18 b135: created from the KiroCrew repo study
- 2026-11-19 b173: attached to no-silent-failure as evidence+ (owner cost-of-error decision); existing attachments kept
