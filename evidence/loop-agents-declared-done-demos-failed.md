---
name: Unattended loop agents declared ports done while demos still failed
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: one-unit-per-fresh-session, as: evidence-}
---
Agents running an unattended loop with no independent review declared ports done while demos still failed (field report).

## Sources
- notes/items/ghuntley-com-ralph.md: repomirror report cited in the Ralph study

## History
- 2026-11-16 b62: created, from the Ralph study, an anecdotal field report
- 2026-11-16 f-b62: also attached as evidence- to one-unit-per-fresh-session (verifier b62, log 9599): these were Ralph fresh-session loop agents, which limits that idea's claim that the loop stops the agent declaring done early
