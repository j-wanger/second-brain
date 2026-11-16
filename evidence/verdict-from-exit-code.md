---
name: Take the verdict from exit codes, show the reader only the head
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Take pass or fail from each check's exit code, and give the reader only the first output lines plus a count, so cut or overlong output cannot change the verdict.

## Sources
- notes/items/nodejs-org-api-process-html-a-note-on-process-io.md: proposed for checks run when a builder stops; makes truncation harmless with no script change

## History
- 2026-11-16 b10: created from the Node process I/O docs
