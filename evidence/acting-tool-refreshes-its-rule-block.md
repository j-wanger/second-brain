---
name: The tool that acts writes and refreshes its own rule block
kind: technique
attached_to:
  - {to: hand-notes-hold-what-rarely-changes, as: technique}
---
Have the tool the agent runs write a short managed rule block into the agent's instruction file, pointing to bundled docs, and rewrite it whenever it goes stale.

## Sources
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: next dev buildAgentRulesBlock, about 600 bytes
- sources/repos/nrwl__nx.md: comment-marked configuration block in CLAUDE.md; the CLI warns when the agent configuration is outdated (unmeasured)

## History
- 2026-11-16 b62: created, from Vercel's AGENTS.md versus skills post
- 2026-11-18 b144: Sources line from the Nx repo
