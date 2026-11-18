---
name: Cap each instruction file's tokens with a lint rule
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
A lint rule caps each Markdown file's token count, by a words-times-factor heuristic or a real tokenizer, with per-glob budgets; on the always-loaded agent file it fires before the index outgrows the context.

## Sources
- sources/repos/jeduden__mdsmith.md: MDS028 token-budget rule and .mdsmith.yml (unmeasured)

## History
- 2026-11-17 b133: created from the mdsmith repo study
