---
name: "A reviewer's finding tool refuses out-of-scope findings at creation"
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
The reviewer records each finding through a tool that rejects, at creation, any finding anchored outside the change's diff or with bad severity, confidence or an empty title, returning a fixed message not to retry.

## Sources
- notes/items/gh-langchain-ai-open-swe.md: Open SWE tools/add_finding.py ("Do not re-anchor or retry")

## History
- 2026-11-16 b28: created, from Open SWE
