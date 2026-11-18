---
name: One rules file for all agents, imported by the others
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Keep one rules file for every coding agent: the agent-specific file (CLAUDE.md) only imports it (@AGENTS.md), and a linter warns when both files exist without that import, since the rules would drift apart.

## Sources
- sources/repos/AntoGA__agents-contract.md: templates/CLAUDE.md holds only the import line; scripts/agents_lint.py raises the warning (unmeasured)
- sources/repos/Fission-AI__OpenSpec.md: the root agent file became a short hand-off to the full file after two copies drifted; skills are generated from templates, yet installed copies still went stale; unmeasured
- sources/repos/com-lihaoyi__mill.md: CLAUDE.md only imports the human developer guide and AGENTS.md points to it, adding one rule to keep working without questions; no linter (unmeasured)
- sources/repos/datalad__datalad.md: CLAUDE.md only imports the tool-neutral AGENTS.md, which sends agents to CONTRIBUTING.md as the authority rather than restating it (unmeasured)
- sources/repos/dequelabs__axe-core.md: CLAUDE.md holds only the @AGENTS.md import (unmeasured)
- sources/repos/openai__skills.md: a migrator symlinks AGENTS.md to the shared file unless harness markers force a copy (unmeasured)
- sources/repos/simonw__claude-code-transcripts.md: CLAUDE.md is only @AGENTS.md, whose rules require test-first work and commits bundling test, code and docs (unmeasured)

## History
- 2026-11-17 b88: created from the agents-contract repo
- 2026-11-17 b93: Sources line added from the OpenSpec repo study
- 2026-11-17 b119: Sources line from the Mill repo study; statement unchanged
- 2026-11-17 b121: Sources line from the DataLad repo study
- 2026-11-17 b121: Sources line from the axe-core repo study
- 2026-11-18 b147: Sources line added from the OpenAI skills catalog repo study
- 2026-11-18 b155: Sources line from the claude-code-transcripts repo study
