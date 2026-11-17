---
name: Fresh-reader audits caught rubrics trusting the agent's own account
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
Early eval rubrics matched trailer text, trusted the agent's self-reported actions or treated a compound shell command as one observation; two fresh-reader audits caught it, and the corrected grader regraded the same immutable transcripts.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: the phase-loaded kernel eval report; how many grades changed is not given

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
