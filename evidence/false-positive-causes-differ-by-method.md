---
name: "False alarm causes differed by test-generation method"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On correct programs, the generator-based method had zero invalid-input false positives and up to 16x fewer in total; Differential Prompting's were mostly invalid inputs, direct chat's mostly wrong oracles.

## Sources
- notes/items/arxiv-org-abs-2404-10304.md: RQ2, gpt-3.5-turbo

## History
- 2026-11-16 b55: created, from the TrickCatcher paper note
