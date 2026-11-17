---
name: Test an agent skill file against the real CLI's help
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
Check that a skill file tells the truth about the CLI: every invocation it names must use commands and options the real CLI's help lists, and its setup invocation is run in a scratch repository.

## Sources
- sources/repos/CapeOfGoodCode__prepush-ci.md: tests/integration/skill_spec.py and its design note; the CLI is the source of truth, so no second list is kept

## History
- 2026-11-17 b90: created from the prepush-ci repo
