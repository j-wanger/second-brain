---
name: Make the edit step a tool-less sub-agent writing search/replace blocks
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
The orchestrator's edit tool takes a natural-language instruction and calls a separate sub-agent with no tools, which sees the file, the instruction and a summarized history of the run, and writes search/replace blocks.

## Sources
- notes/items/arxiv-org-abs-2507-18755.md: Sec. V, patcher

## History
- 2026-11-16 b50: created from Meta's agentic program repair paper
