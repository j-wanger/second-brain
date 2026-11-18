---
name: A prompt rule against a tool was ignored until the tool was blocked
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
Told to use local tools for local files, an agent still made 544 remote read_file calls (reward 0.075); blocking that tool cut output tokens 53.5% and cost 21%, with reward 0.323 against a 0.197 baseline.

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/investigations/codeprobe-evjr-r4/eval_writeup.md; 5 tasks x N=3, one model; the authors say the gap over baseline is within noise; allowing tools only auto-approves, so a disallow flag was needed

## History
- 2026-11-18 b155: created from the codeprobe repo study
