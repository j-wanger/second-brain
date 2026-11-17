---
name: Regression tests pin skill rules and their decision tables
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
Regression-test skill prose: tests assert that normalized normative phrases stay in the skill files and run halt, route and approval decision tables against small code models of each rule, not a live agent.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: tests/test_behavioral_contracts.py; checks phrase presence and rule models, not agent behaviour

## History
- 2026-11-17 b87: created from the Agile V skills repo note
- 2026-11-17 f-b87: verifier b87 (log 13098): moved from skill-file-smells-persist to check-agent-config-in-code, beside lint-instruction-file; it pins required phrases and tests rule models, it never checks for or removes advice smells
