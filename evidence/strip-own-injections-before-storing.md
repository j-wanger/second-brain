---
merged_into: recalled-memory-never-re-extracted
name: Strip the memory's own injected blocks before storing a capture
kind: technique
attached_to:
  - {to: memory-never-recaptures-its-own-output, as: technique}
---
Before storing captured prompts and tool input or output, strip the memory system's own injected context blocks, harness wrappers and user-marked private spans, so memory never re-ingests memory; remove a tag only when a real closing tag exists.

## Sources
- sources/repos/thedotmack__claude-mem.md: src/utils/tag-stripping.ts; an unclosed tag in ordinary prose is left alone (unmeasured)

## History
- 2026-11-18 b159: created from the claude-mem repo study
- 2026-11-18 f-b159: verifier b159 (log 21181): re-attached from dedupe-memory-at-write (near-duplicate merges at save) to the new idea memory-never-recaptures-its-own-output, which the b159 store_gap said no idea covered
- 2026-11-18 f-fix-b163: merged into recalled-memory-never-re-extracted (verifier fix-b163, log 21928): both mark the memory's own injections so capture never stores them; its claude-mem Sources line, with the closing-tag and private-span detail, moved there
