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
- notes/items/agents-md.md: pi loads ancestor and agent-dir instruction files without trust, so a stray file leaks into absent arms; disable discovery, or pin the agent dir and record a manifest of every context file per run

## History
- 2026-11-16 b7: created from pi
- 2026-11-16 b10: Sources line from the AGENTS.md format note; statement unchanged
- 2026-11-16 b48: Sources line added from the HN agentic-setup thread
- 2026-11-16 f-b48: Sources line from news-ycombinator-com-item-id-50366117 removed (verifier b48, log 7122): the thread only remarks that nobody runs such evals; the control arm is the note's proposal
