---
name: Agent files in popular repositories are mostly edited more than once
kind: finding
attached_to:
  - {to: govern-agent-config-like-ci, as: evidence-}
---
In a census of popular, active repositories, 80.0% of AGENTS.md and 67.7% of CLAUDE.md files had more than one commit; 22.7% of CLAUDE.md and 13.5% of AGENTS.md were created in a commit with an AI co-author marker.

## Sources
- sources/repos/pzarzycki__github-coding-metastudy.md: commit counts on non-symlink files only; AI-marker shares are a lower bound
- conflicts with: agent-config-files-rarely-maintained

## History
- 2026-11-18 b150: created from the agent-file census companion site
