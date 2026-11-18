---
name: Each tracking issue carries the rules that route failures to it
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Each flake tracking issue carries its own script of action-from-pattern rules; a new failure goes to the first matching rule's action (skip, post, default), and a failure no issue matches files a new issue.

## Sources
- sources/repos/golang__build.md: cmd/watchflakes/internal/script/script.go; read, not run

## History
- 2026-11-17 b128: created from the Go build (watchflakes) repo study
