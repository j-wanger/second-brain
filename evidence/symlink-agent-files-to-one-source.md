---
name: "Symlink each agent's rules file and skills folder to one source"
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep one instruction file and one skills folder for all coding agents by making each agent-specific path a symlink to them. A clone that cannot write symlinks gets text files instead, and the agent silently loses both.

## Sources
- sources/repos/pnpm__pnpm.md: CLAUDE.md and GEMINI.md link to AGENTS.md, .claude/skills to .agents/skills; Windows clones need core.symlinks=true; unmeasured

## History
- 2026-11-18 b149: created from the pnpm repo study
