---
name: Run a control arm with every context source off
aliases: [clean baseline, absent-everything arm]
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Make the bottom rung an arm with every context source disabled (extensions, skills, context files, templates, external tools, session) and a fixed tool list, so no element leaks into the baseline.

## Sources
- notes/items/gh-earendil-works-pi.md: pi's --no-extensions --no-skills --no-context-files --no-prompt-templates --no-mcp --no-session plus --tools

## History
- 2026-11-16 b7: created from pi
