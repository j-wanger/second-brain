---
name: Change an agent's architecture one step per eval run, with every chain covered
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Change an agent's architecture one step per eval run, require an eval task on every chain a change touches (a script fails on an uncovered chain), read the routes taken, and flag single-repetition flips as possible noise.

## Sources
- notes/items/claude-com-resources-articles-building-agents-when-to-fold-subagents-into-your-m.md: the kit's SKILL.md, chain_coverage.py and compare.py; the post: without a score, a migration is a matter of opinion (unmeasured)
- sources/repos/anthropics__single-agent-loop-kit.md: chain_coverage.py exits 1 when a chain seen in a production trace has no eval task; compare.py flags single-rep flips, changed writes, changed routes, under 2 reps and differing models

## History
- 2026-11-16 b43: created from the fold-subagents post and its kit
- 2026-11-17 b114: Sources line from the single-agent-loop-kit repo
