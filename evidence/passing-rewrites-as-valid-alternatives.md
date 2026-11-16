---
name: Rewrites that pass every test can become checked valid alternatives
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
When a model reimplements a function from its signature and the rewrite passes every test, treat it as a candidate extra correct implementation for the checker's panel, admitted only after a human or differential check.

## Sources
- notes/items/arxiv-org-abs-2504-21798.md: the note's inference from SWE-smith LM Rewrite; untested in the paper

## History
- 2026-11-16 b25: created from SWE-smith
