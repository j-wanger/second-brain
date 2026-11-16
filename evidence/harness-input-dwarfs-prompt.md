---
name: The harness's hidden input dwarfs the user prompt
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Tool definitions were 77%, 72% and 63% of the latest request in three coding agents; the user prompt was under 0.1%. One tool description ran 19,290 characters, longer than all the agent's instruction text.

## Sources
- notes/items/arxiv-org-abs-2610-37332.md: Sec. 5 census of 1,886 releases of five coding agents; shares of text, no effect on outcomes measured

## History
- 2026-11-16 b19: created from the instruction-stack census
