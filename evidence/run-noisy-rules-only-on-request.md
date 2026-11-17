---
name: Run precise rules on every pass and noisy rules only on request
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Split a scanner's rules by precision: anchored formats with literal prefilters and placeholder validators run on every sync, while noisy entropy rules run only on an explicit scan.

## Sources
- notes/items/gh-kenn-io-agentsview.md: agentsview's definite and candidate secret rules (read in code; unmeasured)

## History
- 2026-11-16 f-b46: created (verifier b46, log 6634): split from secret-rules-tiered-with-version-rescan; keeping noisy rules off the routine path is how checks stay acted on, beside place-checks-by-false-positive-bar
