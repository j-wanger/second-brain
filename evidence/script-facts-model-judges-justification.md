---
name: A script finds the facts; one model call judges only justification
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A script computes structural signatures with no model; then one fresh, tool-limited model call judges only whether each is justified or avoidable, citing path:line, and is told not to score.

## Sources
- sources/repos/perplexityai__SPACE.md: slop-score scripts/signatures.py and justify_prompt.py (unmeasured)

## History
- 2026-11-18 b148: created from the SPACE repo study
