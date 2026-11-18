---
name: Tuning tool descriptions beat tuning the system prompt for a small model
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
For a 20B local model, optimizing tool descriptions lifted an eval from 79% (16 cases, 10 runs each) to a 98% peak, while system-prompt optimization alone plateaued at about 86%; imperative MUST and NEVER rules did not help.

## Sources
- sources/repos/eous__turnstone-memory.md: one model, peak rather than averaged score, no confidence intervals

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
