---
name: A bare rate-limit marker killed completed runs
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A harness that killed runs whose log contained a bare "rate limit" marker falsely killed 10 of 17 completed runs in one sweep, because tasks were about rate limiting; only specific quota phrases are matched now.

## Sources
- sources/repos/ControllableModel__SWE-Skills-Bench.md: one sweep, reported only in a code comment

## History
- 2026-11-17 b91: created from the SWE-Skills-Bench repository
