---
name: Generate the agent's tool docs from one command spec, with a drift test
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Generate the command parser, help text and the agent's skill doc from one pure-data command spec, and fail CI when the checked-in skill differs from what the renderer produces.

## Sources
- notes/items/gh-modem-dev-hunk.md: src/session/agent/surface.ts and generate:skill; error messages in the skill generated the same way (unmeasured)
- sources/repos/basicmachines-co__basic-memory.md: per-tool man pages read on demand; SYNOPSIS and PARAMETERS generated from the registry and held byte-equal by drift tests (unmeasured)

## History
- 2026-11-17 b73: created from the hunk repo study
- 2026-11-17 b116: Sources line from the Basic Memory repo note; statement unchanged
