---
name: Mark a learned outcome check advisory and keep code checks authoritative
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Return an advisory flag with every learned outcome label, and keep exit codes, deterministic validators and authoritative state checks as the source of truth; never use the label alone to authorize destructive actions or declare critical work complete.

## Sources
- sources/repos/Balanov__verdict.md: model.py advisory field; HF_MODEL_CARD.md

## History
- 2026-11-17 b89: created from the verdict repo note
