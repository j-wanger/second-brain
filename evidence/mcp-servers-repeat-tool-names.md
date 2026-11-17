---
name: Most public tool servers had model-labelled description smells
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
In 10,831 MCP servers, repeated tool names appeared in 7,894 (73%), wrong parameter meaning in 3,449, a missing return-value description in 3,093, and clutter in 2,904.

## Sources
- notes/items/arxiv-org-abs-2602-18914.md: Section 4.2; labels from gpt-4o-mini with no reported human agreement, so the counts are unverified model output

## History
- 2026-11-17 b73: created from the MCP description-smells paper
