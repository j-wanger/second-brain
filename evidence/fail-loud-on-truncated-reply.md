---
name: A truncated or empty model reply fails the run with its own exit code
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When the model stops for length, exit with a distinct code and print no partial answer; any other non-stop reason, an empty final message or a hit step cap also fails, with no retry.

## Sources
- notes/items/gh-balanov-uncut.md: internal/harness/run.go; length exits 3, step cap exits 4

## History
- 2026-11-16 b20: created from UNCUT
