---
name: "Run a control arm with optional context off"
aliases: [clean baseline, absent-everything arm]
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To test optional context under study, run an arm with that context disabled, such as extensions, skills, context files or templates, keeping required task information, a fixed tool list and protected controls.

## Sources
- notes/items/gh-earendil-works-pi.md: pi's --no-extensions --no-skills --no-context-files --no-prompt-templates --no-mcp --no-session plus --tools
- notes/items/agents-md.md: pi loads ancestor and agent-dir instruction files without trust, so a stray file leaks into absent arms; disable discovery, or pin the agent dir and record a manifest of every context file per run

## History
- 2026-11-16 b7: created from pi
- 2026-11-16 b10: Sources line from the AGENTS.md format note; statement unchanged
- 2026-11-16 b48: Sources line added from the HN agentic-setup thread
- 2026-11-16 f-b48: Sources line from news-ycombinator-com-item-id-50366117 removed (verifier b48, log 7122): the thread only remarks that nobody runs such evals; the control arm is the note's proposal
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
