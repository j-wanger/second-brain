---
name: Compress code to signatures, falling back to the whole file on any parse failure
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before code enters context, parse it and keep signatures and structure, dropping bodies and joining chunks with a visible delimiter. Compression is best-effort: on any parse failure return the uncompressed file, so one bad file cannot fail the whole pack.

## Sources
- sources/repos/yamadashy__repomix.md: src/core/treeSitter/parseFile.ts; the docs claim about 70% fewer tokens with no stated setup (unmeasured)

## History
- 2026-11-18 b164: created from the Repomix repo study
