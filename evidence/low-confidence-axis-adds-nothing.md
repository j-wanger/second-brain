---
name: A low-confidence label axis adds nothing and cannot remove a human's label
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Have a model labeller state a confidence per classification axis; a low-confidence axis adds no label, and only a high-confidence answer may remove a label a person applied.

## Sources
- sources/repos/giampaolo__psutil.md: .github/workflows/triage_labels.py; medium still adds labels, since a third of the corpus lands there and is mostly right; unmeasured

## History
- 2026-11-17 b127: created from the psutil repo study; labeller-confidence-flags-prompt-gaps reads low confidence during prompt work, this one acts on it in production
