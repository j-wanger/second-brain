---
name: Score localization by F1 at several levels
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Score code localization with F1 at file, module and function levels rather than top-K recall, so returning many locations is not rewarded and precision counts.

## Sources
- notes/items/arxiv-org-abs-2603-17829.md: reward in file_localization.py; the paper says to aim for precision
- notes/items/arxiv-org-abs-2410-12468.md: edited file and function names scored against the gold patch with set precision, recall and F1 (calculate_f1.py)
- notes/items/arxiv-org-abs-2606-14066.md: FastContext explorer reward is file-level F1 plus line-level F1 against ranges parsed from the reference patch
- notes/items/arxiv-org-abs-2602-05892.md: ContextBench computes recall and precision at file, tree-sitter definition block and line-range levels on merged intervals
- sources/repos/OpenHands__codescout.md: README reward is the sum of file, module and function F1 against locations parsed from the gold patch

## History
- 2026-11-16 b58: created from CodeScout (arXiv 2603.17829)
- 2026-11-17 b74: Sources line from the SWE-bench Verified patch audit
- 2026-11-17 b75: Sources line from FastContext
- 2026-11-17 b80: Sources line from ContextBench
- 2026-11-17 b100: Sources line from the CodeScout repo study
