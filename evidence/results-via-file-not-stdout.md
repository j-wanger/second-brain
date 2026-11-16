---
name: Pass a child's result through a file or the exit code
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Have a grader or helper write its result to a file (synchronous everywhere) or set the exit code and let it end, instead of printing and forcing exit; read its output on close with a bounded drain, not on exit.

## Sources
- notes/items/nodejs-org-api-process-html-a-note-on-process-io.md: Node docs' exitCode advice and a test runner that waits on close with a 2 s drain

## History
- 2026-11-16 b10: created from the Node process I/O docs
