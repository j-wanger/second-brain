---
name: Turn recorded tool-call sequences into eval cases
kind: technique
attached_to:
  - {to: bad-runs-become-regression-cases, as: technique}
---
Rebuild eval cases from stored traces: each observed tool-call sequence becomes tool_called assertions, samples deduplicated on case id and input, and a human adds the semantic assertions.

## Sources
- sources/repos/cryer__agent-eval.md: distill.py; it mines every recorded run, not only failed ones; unmeasured

## History
- 2026-11-17 b120: created from the agent-eval repo study
