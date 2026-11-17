---
name: Lint skill files with a few static checks
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Check skill files with code: body over 5,000 words, name over 64 chars, description over 1,024 chars, XML tags in the description, and backslash paths found by a regex that strips code first.

## Sources
- notes/items/arxiv-org-abs-2607-01456.md: rq3/scripts/rq3_static_classifier.py; the other 21 smells went to a model judge

## History
- 2026-11-16 b59: created from the SKILL.md smells paper
