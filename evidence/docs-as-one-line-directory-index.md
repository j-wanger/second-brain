---
name: Compress docs into a one-line directory index between markers
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Generate a one-line, pipe-delimited directory index of the docs into the always-loaded file, replacing the text between start and end markers so reruns are idempotent; 40 KB of docs became an 8 KB index with no reported loss.

## Sources
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: next-codemod agents-md.ts

## History
- 2026-11-16 b62: created, from Vercel's AGENTS.md versus skills post
- 2026-11-17 b117: Sources line from the BMAD-METHOD repo study (second-hand)
- 2026-11-17 f-b117: BMAD-METHOD Sources line removed (verifier b117: BMAD supports only the measured 40KB-to-8KB result, already carried by docs-index-in-agents-file-beat-skill, not the pipe-delimited index technique)
