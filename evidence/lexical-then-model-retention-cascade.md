---
name: Decide claim retention by lexical overlap first, a model only in the ambiguous band
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Decide whether a claim survived a rewrite by lexical overlap at the confident ends and send only the ambiguous band to a model. With no adjudicator, or a failed call, answer absent, and never cache a failed call.

## Sources
- sources/repos/intel__dokimi.md: novelty/retention.py; the evidence doc describes a retrieval, NLI and model pipeline the code does not have

## History
- 2026-11-17 b132: created from the dokimi repository
