---
name: "Replaying a tightened credential rule over recorded sessions cut its false steers"
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
  - {to: keep-private-values-out-of-context, as: evidence+}
---
Replayed offline over three batches' session logs, a tightened credential rule cut credential steers from 30 to 2, 19 to 0 and 22 to 0; both survivors were real-shaped tokens an environment dump had exposed.

## Sources
- sources/repos/DevMortimer__pi-warden.md: offline replay, no labelled miss rate for the new rule; the exposure led the eval to filter the child environment

## History
- 2026-11-23 b177: created from pi-warden note item 20 (measurement lens)
