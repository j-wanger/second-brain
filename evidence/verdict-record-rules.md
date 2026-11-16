---
name: Read a model verdict as a record, and refuse conflicts
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Read a schema-bound verdict file first when present. Drop identical duplicate verdicts, raise an error on conflicting ones, and require real booleans rather than strings.

## Sources
- notes/items/gh-github-gh-aw.md: threat-detection result handling; read, not run

## History
- 2026-11-16 b36: created from gh-aw
