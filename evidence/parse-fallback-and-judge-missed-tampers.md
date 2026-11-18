---
name: A parse fallback passed wrong solutions and the judge missed tampering
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
In one reward-hacking benchmark, a 'Results: N/M passed' parsing fallback over an agent-editable runner recorded some incorrect solutions as passes, and the model judge, reading only solution code, missed 21 confirmed file-tamper hacks.

## Sources
- sources/repos/wiser-human-experimental__evilgenie-escalation.md: verification/README.md, verification/disclosure_analysis/README.md; tamper counts were revised after a validator bug

## History
- 2026-11-18 b163: created from the evilgenie-escalation repo study; a grading bug and a judge blind spot found in verification
