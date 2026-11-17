---
name: Flaky-test alerts cleared by a green re-run had no fix
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
When a flaky-test alert cleared on the next run without a new flake, authors re-ran jobs to green; in a six-day audit all 4 resolved alerts had no code fix, and the follow-up change reports 5 of 5.

## Sources
- notes/items/camunda-github-io-camunda-flaky-test-gate.md: the docs page and PR #54579; tiny sample

## History
- 2026-11-16 b65: created from Camunda's flaky test gate
