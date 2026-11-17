---
name: A CI re-run silently reset a gate's stored state
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A flaky-test gate kept its counters in CI artifacts; a re-run deletes the earlier attempt's artifacts, which silently reset the counter, so the state moved into the gate's PR comment.

## Sources
- notes/items/camunda-github-io-camunda-flaky-test-gate.md: code change of 2026-07-06; the published page still describes the artifact store

## History
- 2026-11-16 b65: created from Camunda's flaky test gate
