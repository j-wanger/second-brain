---
name: Ship the skill inside the tool binary, its version held equal by a test
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
Compile the agent skill into the tool binary, make a unit test assert the skill's version equals the tool's, and offer a flag that compares an installed copy, reports which is newer and can rewrite an outdated one.

## Sources
- sources/repos/trailofbits__necessist.md: core/src/skill.rs and README.md, --check-skill with --write (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits necessist repo study
