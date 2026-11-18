---
name: A bot's label was missing from most issues it filed
kind: finding
attached_to:
  - {to: single-writer-agents, as: evidence+}
---
As of 2026-08-27 a flake project held 1194 issues carrying a bot's body marker but only 192 carrying its label; keying ownership on the label would have missed most, and a milestone check would have held back 350.

## Sources
- sources/repos/golang__build.md: code comments in close.go; one snapshot of one project, no trials

## History
- 2026-11-17 b128: created from the Go build (watchflakes) repo study
