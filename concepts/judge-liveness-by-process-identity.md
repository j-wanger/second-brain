---
name: Judge a process alive by its identity, not a bare pid
aliases: [pid reuse, stale pid file, lock holder liveness]
kind: principle
parent: null
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: third-party-marker-shows-start-only, type: overlaps, why: "shared: a leftover signal is read as proof something still runs; differs: this one is a reused pid, that one a marker its setter never has to clear"}
---
Judge whether a process or lock holder is still alive by its identity, such as its pid plus start time, not by a bare pid, since a pid is reused after the process ends.

## Implementations
- notes/items/gh-nukesor-pueue.md: the note names a suite lock that checks liveness with a signal-0 probe on a bare pid as the same failure class, with no recorded failure (unmeasured)

## History
- 2026-11-17 f-b85: created (verifier b85, missed, log 12869): b85's store_gap said no idea covers judging a process or lock holder alive by identity rather than a bare pid, which makes the outcome new; pid-file-reuse-blocked-restart (evidence+) and process-identity-before-signal (technique) attached; placed in stale-or-conflicting-facts, the closest hub
- 2026-11-17 b93: overlaps relation added for the new partial idea third-party-marker-shows-start-only
