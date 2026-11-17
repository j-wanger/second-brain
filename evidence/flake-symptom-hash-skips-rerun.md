---
name: Call a failure flaky on sight when every symptom hash is a known flake
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Abstract each failed test's stack trace and message (masking digits and hex) and look it up by exact hash in a flake-count table; if every symptom has count at least T, call the failure flaky with no re-run.

## Sources
- notes/items/arxiv-org-abs-2310-06298.md: SAP HANA, Section 3.1; otherwise the suite re-runs three times and a passing re-run raises each symptom's count

## History
- 2026-11-16 f-b41: created from the SAP HANA flaky-test paper (verifier b41, log 5607), moved from a Sources line on known-flake-pattern-table
