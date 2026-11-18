---
name: Running in a correctly set-up environment raised test-writing success
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
On a 276-instance reproduction-test benchmark, one agent and model given a CI environment setup reached 28.3% success and 52.4 coverage increase, against 22.8% and 43.6 without it. One leaderboard run per entry; no trials stated.

## Sources
- sources/repos/logic-star-ai__swt-bench.md: docs/runs.csv, OpenHands with Claude Sonnet 3.5, CI setup against vanilla, unittest mode, 2025-02-18

## History
- 2026-11-18 b139: created from the SWT-Bench repo study
