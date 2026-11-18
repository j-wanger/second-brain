---
name: A thin skill stub asks the binary for its own instructions
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Install a thin skill stub that tells the agent to ask the binary for the instructions bundled with that version, with detailed references fetched one at a time on request, so the instructions never drift from the installed tool.

## Sources
- notes/items/gh-vercel-labs-agent-browser.md: cli/src/skills.rs and skill-data/
- sources/repos/gastownhall__beads.md: the skill keeps only decision frameworks and points to the generated bd prime output and --help for the command reference, so it cannot drift from the tool version (unmeasured)

## History
- 2026-11-17 b81: created from vercel-labs/agent-browser
- 2026-11-17 b127: Sources line from the beads repo study; statement unchanged
