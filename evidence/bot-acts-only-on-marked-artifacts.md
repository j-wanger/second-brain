---
name: A bot acts only on what still carries its own marker
kind: technique
attached_to:
  - {to: single-writer-agents, as: technique}
---
A bot writes a fixed marker sentence into every issue it files and acts later only on issues still carrying it; a person rewriting the body removes the marker and takes the issue over.

## Sources
- sources/repos/golang__build.md: cmd/watchflakes/close.go autoIssueMarker; read, not run

## History
- 2026-11-17 b128: created from the Go build (watchflakes) repo study
