---
name: Retry once, then suppress the flake with an expiry
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Retry a failed test once at the same code; a pass marks it flaky, files a bug and adds it to a version-controlled suppression file whose entry expires after 30 days or when the bug closes.

## Sources
- notes/items/microsoft-com-en-us-research-publication-a-study-on-the-lifecycle-of-flaky-tests.md: Microsoft's Flakes system over CloudBuild (ICSE 2020, Sec. 2); a later detection opens a new bug

## History
- 2026-11-16 b48: created from the Microsoft flaky-test lifecycle study
