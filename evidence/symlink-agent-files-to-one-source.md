---
name: "Symlink each agent's rules file and skills folder to one source"
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep one instruction file and one skills folder for all coding agents by making each agent-specific path a symlink to them. A clone that cannot write symlinks gets text files instead, and the agent silently loses both.

## Sources
- sources/repos/pnpm__pnpm.md: CLAUDE.md and GEMINI.md link to AGENTS.md, .claude/skills to .agents/skills; Windows clones need core.symlinks=true; unmeasured
- sources/repos/voidzero-dev__vite-plus.md: packages/cli/src/utils/agent.ts: CLAUDE.md and other agent files are symlinked to one AGENTS.md, copied instead when Windows refuses the symlink with EPERM (unmeasured)
- sources/repos/yamadashy__repomix.md: AGENTS.md, CLAUDE.md and the Copilot and Kiro rule files point to .agents/rules/base.md; a tool that cannot follow a symlink gets a stub naming the file (unmeasured)

## History
- 2026-11-18 b149: created from the pnpm repo study
- 2026-11-18 b162: Sources line from the Vite+ repo study; statement unchanged
- 2026-11-18 b164: Sources line from the Repomix repo study
