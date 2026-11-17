---
name: Read model output through a deterministic parse cascade, not a retry
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Read agent output with a deterministic cascade, strict JSON, then a fenced code block, then the first JSON object, then raw text, instead of calling the model again when the first parse fails.

## Sources
- notes/items/boundaryml-com-blog-schema-aligned-parsing.md: jsonish/parser/entry.rs; the note proposes the four-step form as a cheap reader that avoids retries
- sources/repos/BoundaryML__baml.md: entry.rs tries strict JSON, markdown blocks, every JSON object in the text, then a fixing parser, keeping all candidates for type-directed coercion

## History
- 2026-11-16 b34: created from the schema-aligned parsing study
- 2026-11-17 b90: Sources line from the BAML repo
