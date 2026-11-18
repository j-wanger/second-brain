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
- 2026-11-18 b137: Sources line from the open-swe repo study
- 2026-11-18 f-b137: langchain-ai__open-swe line removed (verifier b137, log 18793): the open-swe note line already cites the same add_finding.py
