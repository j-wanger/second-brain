---
name: Cut long base64 strings to a short preview before they enter context
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Replace long base64 strings in content bound for context with a 32-character preview: data URIs from 40 characters, standalone runs from 256. The context header then says base64 data was truncated.

## Sources
- sources/repos/yamadashy__repomix.md: src/core/file/truncateBase64.ts and outputStyleDecorate.ts (unmeasured)

## History
- 2026-11-18 b164: created from the Repomix repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
