---
name: Re-queue a crashed turn with what it already sent
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Re-queue a turn whose agent process crashed with a note listing what the dead attempt already sent, saying not to send it again; drop and log a message after 3 crashed attempts, so a poison message cannot block the queue.

## Sources
- sources/repos/enes-alatas__spool.md: crashAttemptLimit and lostSends in actor.go

## History
- 2026-11-17 b123: created from the spool repo study
