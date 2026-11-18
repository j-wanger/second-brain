---
name: A guard test holds the convention a skill states
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
When an agent skill states a project convention, such as one test module per mutation kind, add a guard test that fails on any case breaking it, so the rule does not rest on the agent following prose.

## Sources
- sources/repos/trailofbits__mewt.md: skills/add-language-support/SKILL.md and the guard in tests/languages.rs; new languages must be wired into the guard before landing (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits mewt repo study
