---
name: One reviewer rule per file, scoped by path, each run by a fresh-context agent
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Keep one review rule per file, phrased "Flag X. Not: Y." with the Not clause from past false positives; a file-path regex drops irrelevant rules by code, a model picks among the rest, and each runs as a fresh-context reviewer.

## Sources
- notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md: .orca/reviewers/*.md, 11 files; reviewer and coder share one model family; the Not clause's origin is the note's reading
- sources/repos/AlexITC__expense-tracker.md: the same reviewer setup read in the repo: each .orca/reviewers file's body is the system prompt and its files: regex decides whether it fires; no model picker was read

## History
- 2026-11-16 b41: created from the Orca reviewer-gates post
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-17 b108: Sources line from the Orca repo
- 2026-11-17 f-b108: Orca Sources line removed (verifier b108, log 15403): Orca shows only a negative-scope closing line and an LLM picker, not one rule per file with a path regex; held as an Implementations line on scope-model-reviewer-to-narrow-checks
