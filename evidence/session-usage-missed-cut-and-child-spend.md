---
name: Usage summed from a session's messages missed real spend
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Usage summed from a session's assistant messages missed real spend: 9 watchdog-cut replies of about 27k reasoning tokens each were recorded as 0, and one multi-agent run spent $0.089, three times its parent's recorded cost.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/features/usage-accounting.md; cut replies are now estimated at 3.5 characters per token, good to about 25% per reply; sub-agent judge calls still not counted

## History
- 2026-11-18 b151: created from the mu repo study
