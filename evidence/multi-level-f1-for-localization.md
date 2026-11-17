---
name: Score localization by F1 at several levels
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Score code localization with F1 at file, module and function levels rather than top-K recall, so returning many locations is not rewarded and precision counts.

## Sources
- notes/items/arxiv-org-abs-2603-17829.md: reward in file_localization.py; the paper says to aim for precision

## History
- 2026-11-16 b58: created from CodeScout (arXiv 2603.17829)
