---
name: Loading all past tool history at session start was mostly irrelevant
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A memory plugin reports that loading all raw tool history at session start used about 35,000 tokens, about 500 (1.4%) relevant; compressed load-everything used about 25,000, 2,000 relevant (8%); index-first injection about 1,100.

## Sources
- sources/repos/thedotmack__claude-mem.md: docs/public/architecture-evolution.mdx; an illustrative example and version table with no method, session count or model, and relevant is not defined

## History
- 2026-11-18 b159: created from the claude-mem repo study
