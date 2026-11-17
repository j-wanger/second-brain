---
name: An approval policy of on-request behaved like never through an SDK
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
Through one agent SDK version (0.101.0), the approval policy on-request behaved the same as never: no runtime approval happened, so the sandbox mode was the main safety mechanism.

## Sources
- sources/repos/K9i-0__ccpocket.md: docs/codex-sdk-investigation.md; one SDK version, number of trials not stated

## History
- 2026-11-17 b97: created from the ccpocket repo study
