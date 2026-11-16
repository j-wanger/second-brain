---
name: A shared test world failed a night of unrelated agent PRs
kind: finding
attached_to:
  - {to: tests-own-their-data, as: evidence+}
---
One night of agent-written PRs ran 168 CI runs: 49 failed, 195 job-hours, about 90% of a $200 quota. Failures came from a shared seed world agents built in unrelated sessions, not from each PR's change.

## Sources
- notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md: GitHub run history, one incident; each of 8 shards replayed the shared seed, so one bad assumption failed 8 times per run; a snapshot speed-up whose setup took about 11 minutes against a 13-minute full run was merged broken and reverted

## History
- 2026-11-16 b11: created from The Test Suite Was the Incident
- 2026-11-16 f-b11: statement says 168 CI runs, not jobs (verifier b11: the source counts runs, each with 8 shards)
