---
name: A type definition in the prompt beat JSON Schema on tokens and output type
kind: finding
attached_to:
  - {to: represent-prompt-data-for-the-model, as: evidence+}
---
A TypeScript-like type definition of the output schema instead of JSON Schema cut the schema from 56 to 14 tokens; Llama2 7B gave the wrong output type 6% of the time with JSON Schema, 0% with type definitions (100 tests).

## Sources
- sources/repos/BoundaryML__baml.md: vendor blog, one schema, Llama2 7B only; token counts cover the schema, not the prompt; the post says GPT4 usually does fine on small JSON schemas

## History
- 2026-11-17 b90: created from the BAML repo
