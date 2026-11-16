---
name: Write structural checks as a declarative per-task module list
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Each task lists its check modules: substring rules with exclude-file lists, thresholds on repeated needles in one file, and syntax-tree checks that functions call the canonical helpers. Substring rules are fragile, case-specific signals.

## Sources
- notes/items/arxiv-org-abs-2603-27745.md: NITR evaluator/<case>/pipeline.json and run_evaluation_pipeline.py; std::stoi outside the validation file fails as duplicate validation

## History
- 2026-11-16 b26: created from NITR
