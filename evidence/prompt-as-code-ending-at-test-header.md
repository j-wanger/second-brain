---
name: Write the prompt as code that ends at an open test header
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
For a completion model, assemble the prompt as a code file: imports, commented usage snippets, doc comment, signature and body, ending at an open test header so the completion is the test body; brackets are then closed mechanically.

## Sources
- sources/repos/githubnext__testpilot.md: src/promptCrafting.ts assemble and closeBrackets; read, not run

## History
- 2026-11-17 b128: created from the TestPilot repo study
