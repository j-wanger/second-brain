---
name: Every worker return states each success condition met, unmet or deferred
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Pass the accepted intent byte for byte to every worker with its recorded digest; each return must echo the intent line and give one met, unmet or deferred line with evidence per success condition, checked mechanically.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: src/oah/intent.py regexes for the intent and condition lines (unmeasured)

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
- 2026-11-17 f-b97: verifier b97 (log 14161): moved from grader-surfaces-uncertainty (a grader labelling cases it cannot settle) to grade-by-world-evidence, beside graded-acceptance-levels: the worker's attested report format, checked only for shape, that the host then checks
