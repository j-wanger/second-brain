---
name: Long context failed a task by dropping a few decisive requirements
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: score-each-demand, as: evidence+}
  - {to: measure-effective-context-length, as: evidence+}
---
On one frozen code-audit task, 299K chars of relevant or irrelevant context cut passes from 8/10 to 3/10 (p = 0.0698), while requirement coverage stayed at 93-95% of clean: a few decisive obligations dropped.

## Sources
- notes/items/arxiv-org-abs-2607-17937.md: Codex with gpt-5.4-mini, ten scoreable runs per cell, 24-check frozen verifier; exploratory, not significant

## History
- 2026-11-16 b59: created from the context-rot white-box study
- 2026-11-18 f-assess: attached to measure-effective-context-length as evidence+ (assessment item 2); passes fell from 8/10 at 11K to 3/10 at 299K chars on one task, a measured drop with context length; existing attachments kept, as the finding still bears on them
