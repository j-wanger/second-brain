---
name: Vendor-run, schema-aligned parsing of text beat native function calling
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
---
In a vendor-run function-calling benchmark comparison, n=1000 per model, lenient schema-aligned parsing of text scored 91.7-94.4% against 19.8-87.5% for native function calling; it measures parse success on 2024 models, unverified.

## Sources
- notes/items/boundaryml-com-blog-schema-aligned-parsing.md: vendor table; measures parse success, not gate safety

## History
- 2026-11-16 b34: created from the schema-aligned parsing study
