---
status: dropped
dropped_why: "verifier b163 (log 21632): note-what-the-record-lacks already states it (notes for what the record cannot show, such as rejected alternatives); its source line moved there"
name: Record dead ends and load-bearing code where agents will read them
aliases: [negative-results memory, don't re-chase list]
kind: pattern
parent: null
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: induce-routines-from-successes, type: contrasts, why: "that one keeps the fix that followed a failure and avoids cataloguing failures; this one keeps the measured failure itself, because the lesson is not to try again"}
---
Keep an agent-facing record of approaches measured not to help and code that looks removable but is load-bearing, each with its reason, so later agents neither re-chase a dead end nor simplify away what was needed.

## Implementations
- sources/repos/webpro-nl__knip.md: a performance guide for agents lists measured dead ends ("don't re-chase") and load-bearing glob and gitignore code ("don't simplify"), each with the reason it exists (unmeasured)

## History
- 2026-11-18 b163: created from a second knip repo study; no idea held a record of falsified work kept so agents do not redo it
- 2026-11-18 f-b163: dropped (verifier b163, log 21632): a rival of note-what-the-record-lacks, which already holds a near-identical rejected-approaches list and was not checked; its knip line moved there
