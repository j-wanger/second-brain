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
- sources/repos/jeduden__mdsmith.md: repo study: a review subagent loads rule-backed patterns from the installed CLI at review time and uses their signal and fix text verbatim, so new rules arrive without a plugin update
- sources/repos/modem-dev__hunk.md: scripts/generate/generate-skill.ts; the installed skill is a pointer to the CLI's skill command, so it always matches the binary's version (unmeasured)
- sources/repos/vercel-labs__agent-browser.md: SKILL.md stub points only at skills get core and is hidden from CLI listings (unmeasured)

## History
- 2026-11-17 b81: created from vercel-labs/agent-browser
- 2026-11-17 b127: Sources line from the beads repo study; statement unchanged
- 2026-11-17 b133: Sources line from the mdsmith repo study; statement unchanged
- 2026-11-18 b142: Sources line from the Hunk repo study; statement unchanged
- 2026-11-18 b162: Sources line from a second agent-browser note; statement unchanged
