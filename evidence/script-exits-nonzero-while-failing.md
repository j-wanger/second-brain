---
name: Move a fragile procedure into a script that fails while failures remain
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Move a fragile procedure, such as reading CI checks across field drift and log fallbacks, into a script that exits non-zero while failures remain; keep the manual commands as a fallback and require approval before any fix.

## Sources
- notes/items/gh-openai-skills.md: gh-fix-ci skill, scripts/inspect_pr_checks.py; unmeasured

## History
- 2026-11-16 b60: created from the openai/skills repo study
