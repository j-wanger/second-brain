---
name: Repair model output into a parseable form, keeping the part understood
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Rewrite a model completion's syntax tree into the form the consuming code can parse, drop trailing unparsable statements, and keep statements the code cannot model, so partly understood output still enters.

## Sources
- notes/items/gh-microsoft-codamosa.md: outputfixers.py fixup_result and astscoping.py

## History
- 2026-11-16 b57: created from CodaMosa
