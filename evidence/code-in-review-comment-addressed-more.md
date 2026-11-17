---
name: Review comments that were mostly code were addressed more often
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
AI review comments that were over half code were addressed 23.2% of the time, against 4.2% for comments with no code; an association from a random forest read with SHAP, not a cause.

## Sources
- notes/items/arxiv-org-abs-2508-18771.md: Table XV

## History
- 2026-11-17 b82: created from the AI code review GitHub Actions study (arXiv 2508.18771)
- 2026-11-17 f-b82: moved from show-machine-fix-to-who-acts to feedback-names-the-failure (verifier b82, log 12442): the finding is about comment format, not who sees the fix
