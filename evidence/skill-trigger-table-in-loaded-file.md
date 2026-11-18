---
name: Point to each skill from a trigger table in the always-loaded file
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Put a table in the always-loaded instruction file with one line per skill naming when to invoke it; the post says this made invocation consistent.

## Sources
- notes/items/blog-langchain-com-evaluating-skills.md: skills/CLAUDE.md; no number given for the improvement
- notes/items/arxiv-org-abs-2602-20478.md: two trigger tables in the always-loaded file map "touching or researching X" to an agent marked MUST invoke and "after modifying files in dir Y" to a post-change reviewer; unmeasured
- sources/repos/arisvas4__codified-context-infrastructure.md: the constitution-writing guide requires prescriptive MUST-invoke triggers, both before work and after changes, and caps each feature at 5-10 breadcrumb lines pointing to on-demand docs; unmeasured

## History
- 2026-11-16 b30: created from LangChain's Evaluating Skills
- 2026-11-16 b58: Sources line from Codified Context; statement unchanged
- 2026-11-17 b115: Sources line from the companion repo; statement unchanged
