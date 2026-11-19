---
name: Cut long tool output with a count of what was removed
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Cut tool output over 30,000 characters with a marker saying how many characters were removed, and optionally save each pipeline stage's output to a file, so a truncated view loses nothing.

## Sources
- notes/items/vercel-com-blog-we-removed-80-percent-of-our-agents-tools.md: Vercel's bash-tool, src/tools/bash.ts and its experimental tee option

## History
- 2026-11-16 b12: created from Vercel's tool-removal post
- 2026-11-18 b162: Sources line from the bash-tool repo study; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21476): sources/repos/vercel-labs__bash-tool.md line removed: the item was created from Vercel's post about this same bash-tool code (src/tools/bash.ts and its tee option); a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-output-states-its-limits (consolidation): truncation marker states how much was removed
