---
name: A parsed shell-command similarity matched humans 80% of the time
kind: finding
attached_to:
  - {to: shortened-context-keeps-next-action, as: mixed}
---
A tree-sitter-parsed bash-command similarity (verb, target files, patterns, line ranges) agreed with human labels 80% of the time on 100 pairs, so a next-action match is a usable but modest measure.

## Sources
- notes/items/arxiv-org-abs-2607-02911.md: Sec. VI-C; src/reward/bash_similarity.py

## History
- 2026-11-17 b81: created from CoACT (action-preserving observation compression)
- 2026-11-18 x: attached both for and against shortened-context-keeps-next-action; now one mixed attachment (owner ruling: mixed type)
