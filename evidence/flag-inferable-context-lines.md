---
name: Flag context-file lines the agent could infer from the manifest
kind: technique
attached_to:
  - {to: note-what-the-record-lacks, as: technique}
---
Flag lines in always-loaded context files that tell the agent what it can already infer from the project manifest, such as naming a framework that is a listed dependency, as wasted tokens.

## Sources
- sources/repos/YawLabs__ctxlint.md: ctxlint redundancy check (unmeasured)

## History
- 2026-11-17 b108: created from the ctxlint repo study
