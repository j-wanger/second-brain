---
name: A 100-line bash-only agent reportedly matched the custom interface
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
  - {to: tool-interface-is-context, as: evidence-}
---
The team that showed a custom agent interface beating shell-only tools in 2024 moved to a bash-only agent of about 100 lines, which they say matches the full interface's performance.

## Sources
- notes/items/gh-swe-agent-swe-agent.md: README claim, not re-measured by the note; that it holds for current models is the note's inference
- conflicts with: aci-beat-shell-only

## History
- 2026-11-16 b60: created from the SWE-agent repo study
- 2026-11-16 f-b60: also attached as evidence- to tool-interface-is-context, and 'with current models' removed from the statement as the note's inference (verifier b60, log 9350)
