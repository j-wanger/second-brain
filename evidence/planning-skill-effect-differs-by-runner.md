---
name: A planning skill helped one agent runner resume and not another
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
With a planning skill, Claude Code created its plan files 2/5 against 0/5 and resumed from its plan 4/5 against 0/5; PydanticAI created them 5/5 but resumed 0/5. Creation cost 340k against 111k tokens.

## Sources
- sources/repos/OthmanAdi__planning-with-files.md: docs/skill-lens.md, contributor-reported; five runs per arm, judge is the same model as one runner, counts varied between runs, and model, runner and environment are not isolated

## History
- 2026-11-17 b101: created from the planning-with-files repo study
- 2026-11-17 f-b101: moved from record-harness-version to select-changes-with-the-deployed-agent (verifier b101, log 14627): the runners also used different models, so it cannot show a harness effect with the model unchanged
