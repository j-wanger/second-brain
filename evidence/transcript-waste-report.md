---
name: Rank a session's waste from its transcript
kind: technique
attached_to:
  - {to: score-process-from-the-log, as: technique}
---
Read the transcript with code and rank token and dollar waste: the same file read three or more times unchanged, tool results over 10000 tokens kept in context, cache rewrites after gaps past the 300-second cache lifetime, and polling loops.

## Sources
- sources/repos/RyanAlberts__best-of-Agent-Harnesses.md: skills/session-waste-report/scripts/waste.py; unmeasured

## History
- 2026-11-17 b103: created from the best-of-Agent-Harnesses repo study
