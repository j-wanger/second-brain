---
name: Hold a no-solutions supervisor by denying it write tools
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
A supervisor that must not do the work itself runs with agent-spawn, write and edit tools disallowed: it can read files and run evals, and its only output is a config block.

## Sources
- notes/items/gh-caoshiyi-eat.md: EAT supervisor is claude --print with Agent,Write,Edit,NotebookEdit disallowed
- notes/items/gh-disler-claude-code-hooks-mastery.md: a team validator agent is made read-only by disallowedTools Write, Edit, NotebookEdit in its config, not by prompt
- sources/repos/disler__claude-code-hooks-mastery.md: a read-only validator agent paired with a builder has Write, Edit and NotebookEdit removed by disallowedTools in its config

## History
- 2026-11-16 b53: created from EAT
- 2026-11-17 b73: Sources line from the hooks-mastery repo study
- 2026-11-17 b122: Sources line from the hooks-mastery repo note
