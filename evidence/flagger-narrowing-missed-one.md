---
name: A narrowing flagger plus the guard missed 1 of 192 judgment violations
kind: finding
attached_to:
  - {to: judgment-only-narrows-the-guard, as: evidence+}
---
A fine-tuned 1.5B flagger caught 95 of 96 judgment-only violations with 4 of 108 legitimate requests flagged; with the guard, the pair missed 1 of 192, and a prompted frontier model flagger did as well (190 of 192).

## Sources
- notes/items/arxiv-org-abs-2611-01043.md: training code withheld; simulated requests

## History
- 2026-11-16 b43: created from Dependable Agents Need Hard and Fuzzy Rules
