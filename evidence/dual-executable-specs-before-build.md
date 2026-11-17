---
name: Write architecture and behaviour checks before the build
kind: technique
attached_to:
  - {to: agree-done-before-work, as: technique}
---
Before the build, earlier agent stages write two scripts: an architecture check that units exist, relations hold and data flows along each call chain, and behaviour tests of outputs, boundaries and state changes; the builder must pass both.

## Sources
- notes/items/arxiv-org-abs-2607-26777.md: CodeSpec orchestrator.py, three mini-SWE-agent stages on one model; "do not weaken the specs" is only a prompt line

## History
- 2026-11-16 b51: created from CodeSpec
