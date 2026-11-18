---
name: Turn recorded tool-call sequences into eval cases
status: dropped
kind: technique
attached_to:
  - {to: bad-runs-become-regression-cases, as: technique}
---
Rebuild eval cases from stored traces: each observed tool-call sequence becomes tool_called assertions, samples deduplicated on case id and input, and a human adds the semantic assertions.

## Sources
- sources/repos/cryer__agent-eval.md: distill.py; it mines every recorded run, not only failed ones; unmeasured

## History
- 2026-11-17 b120: created from the agent-eval repo study
- 2026-11-17 f-b120: dropped (verifier b120, log 16823: it snapshots tool calls from every run as expected behaviour, so applied to a bad run it encodes the failure; it does not carry out bad-runs-become-regression-cases, and no idea covers mining traces into eval cases)
