---
name: Record dead ends and load-bearing code where agents will read them
aliases: [negative-results memory, don't re-chase list]
kind: pattern
parent: null
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: learn-the-fix-not-the-failure, type: contrasts, why: "that one keeps the fix that followed a failure and avoids cataloguing failures; this one keeps the measured failure itself, because the lesson is not to try again"}
---
Keep an agent-facing record of approaches measured not to help and code that looks removable but is load-bearing, each with its reason, so later agents neither re-chase a dead end nor simplify away what was needed.

## Implementations
- sources/repos/webpro-nl__knip.md: a performance guide for agents lists measured dead ends ("don't re-chase") and load-bearing glob and gitignore code ("don't simplify"), each with the reason it exists (unmeasured)

## History
- 2026-11-18 b163: created from a second knip repo study; no idea held a record of falsified work kept so agents do not redo it
