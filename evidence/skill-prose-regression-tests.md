---
name: Regression tests pin skill rules and their decision tables
kind: technique
attached_to:
  - {to: skill-file-smells-persist, as: technique}
---
Regression-test skill prose: tests assert that normalized normative phrases stay in the skill files and run halt, route and approval decision tables against small code models of each rule, not a live agent.

## Sources
- sources/repos/Agile-V__agile_v_skills.md: tests/test_behavioral_contracts.py; checks phrase presence and rule models, not agent behaviour

## History
- 2026-11-17 b87: created from the Agile V skills repo note
