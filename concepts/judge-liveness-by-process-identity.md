---
name: Judge a process alive by its identity, not a bare pid
aliases: [pid reuse, stale pid file, lock holder liveness]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: third-party-marker-shows-start-only, type: overlaps, why: "shared: a leftover signal is read as proof something still runs; differs: this one is a reused pid, that one a marker its setter never has to clear"}
---
Judge whether a process or lock holder is still alive by its identity, such as its pid plus start time, not by a bare pid, since a pid is reused after the process ends.

## Implementations
- notes/items/devblogs-microsoft-com-oldnewthing-20110107-00-p-11803.md: Chen: a recorded process ID can name a stranger after the process exits; only creation time is safe to use as identity

## History
- 2026-11-17 f-b85: created (verifier b85, missed, log 12869): b85's store_gap said no idea covers judging a process or lock holder alive by identity rather than a bare pid, which makes the outcome new; pid-file-reuse-blocked-restart (evidence+) and process-identity-before-signal (technique) attached; placed in stale-or-conflicting-facts, the closest hub
- 2026-11-17 b93: overlaps relation added for the new partial idea third-party-marker-shows-start-only
- 2026-11-17 f-fix-b87: verifier fix-b87 (log 13478): the pueue note's remark about a project's own suite lock moved to the consumption layer (project-specific); replaced by the Old New Thing line on process identity; statement unchanged
