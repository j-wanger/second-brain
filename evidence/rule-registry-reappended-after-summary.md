---
name: "Extract standing rules into a registry re-appended after each summary"
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
A small model reads each user turn and returns any standing rule with a verbatim evidence span; items whose span is absent from the turn are dropped; the registry sits outside the history and is appended after each summary.

## Sources
- notes/items/arxiv-org-abs-2608-11242.md: a model call per user turn; the general prompt returned nothing on coding-issue rules
- sources/repos/ZhiqiEliWang__compaction-integrity.md: the repo code; an unsure extractor returns nothing, and evidence is matched sentence by sentence after quote and case folding; items already in the registry are dropped

## History
- 2026-11-16 b42: created from the side-constraint compaction paper
- 2026-11-17 b109: Sources line from the compaction-integrity repo study
