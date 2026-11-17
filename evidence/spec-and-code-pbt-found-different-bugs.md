---
name: Spec-driven and code-driven property tests found mostly different bugs
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
  - {to: checker-sees-intent-not-code, as: evidence-}
---
Of 169 distinct bugs, nearly 60% were found by only one of the spec-driven and code-driven arms: spec-driven's unique bugs broke documented workflows, code-driven's concerned implementation robustness.

## Sources
- notes/items/neurips-cc-virtual-2026-171477.md: abstract only, 25 applications; the spec-driven arm also reads the code after writing invariants

## History
- 2026-11-16 b57: created from Spec-Driven PBT
