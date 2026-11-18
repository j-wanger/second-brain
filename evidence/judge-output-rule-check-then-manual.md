---
name: Re-ask a judge whose verdict breaks a structural rule, then hand it to a person
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Check a judge's verdict against a rule it cannot break, such as no memory error at step 1. On violation, re-ask with a warning up to 2 times, then return an analysis failure at confidence 0.0 for manual review.

## Sources
- sources/repos/ulab-uiuc__AgentDebug.md: detector/critical_error_detection.py; read, not run

## History
- 2026-11-18 b161: created from the AgentDebug repo note
