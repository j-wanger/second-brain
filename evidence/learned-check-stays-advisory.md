---
name: Mark a learned outcome check advisory and keep code checks authoritative
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Return an advisory flag with every learned outcome label, and keep exit codes, deterministic validators and authoritative state checks as the source of truth; never use the label alone to authorize destructive actions or declare critical work complete.

## Sources
- sources/repos/Balanov__verdict.md: model.py advisory field; HF_MODEL_CARD.md
- sources/repos/betterleaks__betterleaks.md: docs/config.md: a model's positive verdict stays needs_validation unless a live service verifies the credential (unmeasured)

## History
- 2026-11-17 b89: created from the verdict repo note
- 2026-11-17 b116: Sources line from the betterleaks repo note; statement unchanged
