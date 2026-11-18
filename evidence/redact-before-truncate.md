---
name: Redact a logged string before cutting it to length
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
In an append-only per-run evidence log, redact each string before length-capping it: truncating a structured secret such as a PEM block can remove the closing marker the redactor needs while the secret body stays.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt_sleep/evidence.py, a JSONL chain from session to staged output (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
