---
name: Cut long tool output with a count of what was removed
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cut tool output over 30,000 characters with a marker saying how many characters were removed, and optionally save each pipeline stage's output to a file, so a truncated view loses nothing.

## Sources
- notes/items/vercel-com-blog-we-removed-80-percent-of-our-agents-tools.md: Vercel's bash-tool, src/tools/bash.ts and its experimental tee option

## History
- 2026-11-16 b12: created from Vercel's tool-removal post
