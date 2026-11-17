---
name: Size a prompt-change eval to the decision it changes
kind: technique
attached_to:
  - {to: bad-runs-become-regression-cases, as: technique}
---
Size a prompt-change eval to the decision it changes: stop each cell once the decision is declared, grade the declared result, and use one fixture the old prose failed and one both must pass; this cannot test auto-activation.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: plus one fixture per additional leg of the condition; the cell tells the agent to read the skill, so activation goes untested

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
