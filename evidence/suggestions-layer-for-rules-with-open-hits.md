---
name: "Keep rules existing code breaks in a separate error-level layer"
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Put a new rule that existing code breaks in a separate suggestions config at error level, so CI's main config stays green while the agent's loop, which blocks only on errors, still shows it on new code.

## Sources
- sources/repos/clirimajeti__eslint-pattern-rules.md: SKILL.md step 4 (unmeasured)

## History
- 2026-11-17 b119: created from the eslint-pattern-rules repo study
