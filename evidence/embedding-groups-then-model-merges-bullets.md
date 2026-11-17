---
name: Group near-duplicate bullets by embedding, then a model merges each group
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Embed each learned context bullet, group pairs at cosine 0.90 or more, and have a model merge each group into one bullet that keeps the first ID and the summed helpful and harmful counts.

## Sources
- sources/repos/ace-agent__ace.md: ace/core/bulletpoint_analyzer.py with all-mpnet-base-v2; off by default (unmeasured)

## History
- 2026-11-17 b110: created from the ACE repo study
