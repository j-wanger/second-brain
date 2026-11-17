---
name: A rule is guardable only when one tool call shows the break
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Sort rules before guarding them: a rule becomes a hook only when a single tool call shows the break, as a forbidden command, protected path or forbidden tool. Order and judgment rules stay as text.

## Sources
- notes/items/gh-ryanalberts-best-of-agent-harnesses-tree-main-skills-rules-to-guards.md: rules.json kinds forbid_command, protect_path, forbid_tool and advice; unmeasured
- sources/repos/Bande-a-Bonnot__Boucle-framework.md: rule lines tagged @enforced are sorted by regex into file, branch, bash and prior-tool guards; unmeasured
- sources/repos/RyanAlberts__best-of-Agent-Harnesses.md: skills/rules-to-guards checkable-rules.md and rules.py split rules into checkable and advice-only; unmeasured

## History
- 2026-11-16 b47: created from the rules-to-guards study
- 2026-11-17 b89: Sources line from the Boucle repo note
- 2026-11-17 b103: Sources line from the best-of-Agent-Harnesses repo study
