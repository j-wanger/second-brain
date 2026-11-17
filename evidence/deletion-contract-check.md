---
name: Ask of each removed chunk whether it carried a contract
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
When a change removes code, ask of each removed chunk whether it carried a contract the change neither restored nor retired.

## Sources
- notes/items/gh-bmad-code-org-bmad-method.md: BMAD-METHOD references/deletion-check.md, run inside another reviewer's turn only when code was removed

## History
- 2026-11-16 b45: created from BMAD-METHOD
