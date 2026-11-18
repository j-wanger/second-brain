---
name: Retrieve tools in two stages, servers first
kind: technique
attached_to:
  - {to: hybrid-retrieval, as: technique}
---
Score each tool server by the higher of its description and summary similarity to the query; keep the top 5, score their tools by server score times tool similarity times the larger of the two, and return the top 3.

## Sources
- sources/repos/icip-cas__LiveMCPBench.md: matcher.py and router.py; both cut-offs are environment settings

## History
- 2026-11-17 b132: created from the LiveMCPBench repository
