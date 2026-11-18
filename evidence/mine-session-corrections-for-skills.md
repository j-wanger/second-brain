---
name: Mine session logs for repeated requests and user corrections
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Find skill candidates in session logs: a script counts repeated requests and tool sequences and flags user corrections by opening words. Corrections are the know-how to encode; a request never corrected likely needs no skill.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-toolsmith read_session_log.py and from-logs.md; a heuristic, read as leads; unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
