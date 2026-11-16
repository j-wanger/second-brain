---
name: Prompt cuts that looked free on easy tasks broke hard ones
aliases: [easy-task cut test]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
  - {to: scaffolding-expires-with-the-model, as: evidence-}
---
Cuts to a coding agent's prompt that looked free on easy tasks took it from 60% to 0% on harder ones.

## Sources
- notes/items/gh-garrytan-g-harness-evals.md: the program's prompt-cut findings; task counts not given in the note

## History
- 2026-11-16 b9: created from g-harness-evals
