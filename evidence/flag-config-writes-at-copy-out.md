---
name: At copy-out, flag new agent-config files, dotfile scripts and installs
kind: technique
attached_to:
  - {to: agent-output-is-hostile-at-copy-out, as: technique}
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
When copying an agent's work out, flag any new or changed agent-config file (AGENTS.md, CLAUDE.md, .cursorrules), any new dotfile script, any chmod +x, and any package-install attempt in the transcript.

## Sources
- notes/items/arxiv-org-abs-2607-20759.md: the note's proposal from IssueTrojanBench's attacks, about 30 lines plus a planted-fixture test; unbuilt

## History
- 2026-11-17 b76: created from IssueTrojanBench
