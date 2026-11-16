---
name: "The model returns a test file; the harness builds the command"
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Have the model return only a test file's path, content and name as typed fields; the harness builds the test command itself, and any answer that carries a command is refused whole.

## Sources
- notes/items/gh-saphan-ai-proven.md: Proven internal/agent/prover/prover.go

## History
- 2026-11-16 b28: created, from Proven
