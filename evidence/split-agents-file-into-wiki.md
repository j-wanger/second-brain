---
name: "Serve an instruction file as per-topic files behind a one-line hint"
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Split the repository's instruction file on its level-2 headings into per-topic files in a folder, and give the agent only a hint to read or grep that folder. A file without level-2 headings lands whole in one overview file.

## Sources
- sources/repos/codeprakhar25__context-files-coding-agents.md: the selective arm of an AGENTS.md delivery ablation; the shipped file of one repo used only level-3 headings, so its split produced one overview

## History
- 2026-11-17 b119: created from the context-files-coding-agents repo study
