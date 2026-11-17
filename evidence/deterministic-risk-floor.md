---
name: Deterministic triggers set a risk floor a score may only raise
kind: technique
attached_to:
  - {to: judgment-only-narrows-the-guard, as: technique}
---
Deterministic triggers, such as a production release, set a minimum risk level; a scored risk assessment may raise the level above that floor, but a selection below it is rejected unless an authorized exception backs it.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: docs/agile-v-runtime/11_RISK_ASSESSMENT_V2.md and contracts/semantics.py; read in code, unmeasured
- sources/repos/KenSuh__open-agent-harness.md: src/oah/routing.py scores difficulty by rules, risk paths raise it, and a review's floor is rescored from scope alone so no caller can lower it (unmeasured)

## History
- 2026-11-17 b87: created from the Agile V skills repo note
- 2026-11-17 b97: Sources line from the open-agent-harness repo study
