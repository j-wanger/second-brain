---
name: Show lint errors inside their enclosing function, not as line numbers
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Show lint errors to the model marked inside their enclosing function or class instead of as bare file, line and column output, because models handle source line numbers poorly.

## Sources
- sources/repos/Aider-AI__aider.md: linter.py and the 2024-05-22 linting post; unmeasured

## History
- 2026-11-17 b87: created from the aider repo note
