---
name: An agent-run verification pass kept blocked and not-run apart from pass
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
One weekly agent-run verification pass over a 779-ID feature map recorded 733 IDs: 633 pass-only, 88 known failures, 4 new product failures, 46 blocked-only. Of 1554 checks, blocked (98) and not-run (126) stayed separate; no fail was relabeled pass.

## Sources
- sources/repos/OpenHands__OpenHands.md: verify-openhands weekly report, snapshot 2026-10-17, one run on a fork, no non-agent baseline

## History
- 2026-11-17 b100: created from the OpenHands Agent Canvas repo study
