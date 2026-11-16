---
name: Sort each rule by what can check it
aliases: [rule buckets, rubric compile]
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
  - {to: enforce-advice-at-action-points, as: technique}
---
Tag each instructing sentence by its checker: a linter, a script (counting, ordering, length), a model judge reading the diff, a check needing the whole repo, or none (process rules). Only judge rules cost a model call.

## Sources
- notes/items/gh-coldteadotai-abide.md: Abide compiles instruction-file rules into five buckets, each quoting the user's words and line
- notes/items/gh-eqtylab-cupcake.md: the note proposes one tag per rule naming the tool that enforces it, or text, so rules held by tools show apart from those that need memory
- notes/items/gh-yawlabs-ctxlint.md: hard-enforcement-missing finds NEVER/ALWAYS lines naming a command that no hook or deny entry backs, a first pass at tool-held versus text-only; skips lowercase wording

## History
- 2026-11-16 b5: created from Abide
- 2026-11-16 b36: Sources line from Cupcake
- 2026-11-16 b39: Sources line added from ctxlint
