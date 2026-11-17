---
name: A single-instance check that trusted a bare pid blocked restart
kind: finding
attached_to:
  - {to: judge-liveness-by-process-identity, as: evidence+}
---
A queue daemon's single-instance check trusted a bare pid; on Windows its pid file survived a service stop, and a reused pid blocked restart.

## Sources
- notes/items/gh-nukesor-pueue.md: pueue daemon/pid.rs and open issue 681; one platform, one reported issue

## History
- 2026-11-17 f-b85: created (verifier b85, missed, log 12869) from pueue
