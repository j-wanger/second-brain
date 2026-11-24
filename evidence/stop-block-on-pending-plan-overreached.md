---
name: Blocking a stop on pending plan phases pushed the agent on unasked
kind: finding
attached_to:
  - {to: block-stop-while-step-pending, as: evidence-}
  - {to: block-stop-on-open-todos, as: evidence-}
---
A stop hook that blocked the first stop while plan phases were pending pushed a coding agent into the next phase without the user asking; it became an advisory message, as an incomplete plan alone never blocks a stop.

## Sources
- sources/repos/OthmanAdi__planning-with-files.md: CHANGELOG, Codex adapter stop hook; one reported issue, no rate given (the case to avoid)

## History
- 2026-11-23 b178: created from the planning-with-files repo study (removal lens): an observed limit of blocking stops on open work
