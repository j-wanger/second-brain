---
name: Count an arm only if its mechanism actually fired
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
In a two-arm comparison of one switch, with isolated data directories, seeded state and deterministic graders, require that the arm's mechanism actually fired in at least 2 of 3 runs, so a dormant arm cannot pass vacuously.

## Sources
- notes/items/gh-thedotmack-claude-mem.md: claude-mem's read-gate eval verdict

## History
- 2026-11-16 b61: created from claude-mem
