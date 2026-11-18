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
- sources/repos/garrytan__g-harness-evals.md: findings/prompt-cuts; 60.4% to 0.0% with two layers cut together; on easy tasks the memory cut saved 19% per trial

## History
- 2026-11-16 b9: created from g-harness-evals
- 2026-11-17 b126: Sources line added from the g-harness-evals repo study
