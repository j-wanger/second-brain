---
name: "The model returns a test file; the harness builds the command"
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Have the model return only a test file's path, content and name as typed fields; the harness builds the test command itself, and any answer that carries a command is refused whole.

## Sources
- notes/items/gh-saphan-ai-proven.md: Proven internal/agent/prover/prover.go
- sources/repos/saphan-ai__proven.md: Proven prover.go (ADR-0025), plus data queries from a closed template list whose values are format-checked and refused, never escaped

## History
- 2026-11-16 b28: created, from Proven
- 2026-11-18 b154: Sources line from the Proven repo study; statement unchanged
