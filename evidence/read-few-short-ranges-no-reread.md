---
name: Prompt the solver to read a few short ranges and never re-read
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Tell the main agent to skip delegated search when the issue names the file, trust the returned listing, read only the 1-2 most relevant ranges of 80 lines or fewer, and never re-read.

## Sources
- notes/items/arxiv-org-abs-2606-14066.md: FastContext main-agent prompt, Appendix E.2; untested as a separate variable

## History
- 2026-11-17 b75: created from FastContext
