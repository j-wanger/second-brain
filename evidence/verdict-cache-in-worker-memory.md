---
name: Cache model verdicts where the judged agent cannot write
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
Cache model verdicts only in a long-lived worker's memory, keyed by SHA-256 of the full request; an on-disk cache was rejected because the judged agent could compute the key and pre-write an all-clear answer.

## Sources
- sources/repos/FailproofAI__failproofai.md: jev-throttle.ts; signing entries would not help, since any key the hook can read the agent can read too

## History
- 2026-11-17 b93: created from the failproofai repo study
