---
name: One rules file for all agents, imported by the others
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep one rules file for every coding agent: the agent-specific file (CLAUDE.md) only imports it (@AGENTS.md), and a linter warns when both files exist without that import, since the rules would drift apart.

## Sources
- sources/repos/AntoGA__agents-contract.md: templates/CLAUDE.md holds only the import line; scripts/agents_lint.py raises the warning (unmeasured)

## History
- 2026-11-17 b88: created from the agents-contract repo
