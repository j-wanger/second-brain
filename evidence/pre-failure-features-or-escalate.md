---
name: Score a failure only from pre-failure data, and escalate when that data is missing
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Use only data from before the failure as features, banning logs to avoid leakage; when key features are missing, disable automatic rerun and escalate the failure to a person.

## Sources
- notes/items/arxiv-org-abs-2603-23054.md: Section 4.1; 120 seconds of telemetry, approved CI metadata and the test's history

## History
- 2026-11-16 b41: created from the SCOUT flaky-triage paper
