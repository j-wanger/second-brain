---
name: Synthesize a per-query cheatsheet from the nearest past pairs
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
---
Embed past inputs, take the top 3 by cosine similarity, place their input-output pairs with the most similar last, next to the question, and have a curator call synthesize them into a cheatsheet for this query.

## Sources
- sources/repos/suzgunmirac__dynamic-cheatsheet.md: dynamic_cheatsheet/language_model.py, retrieve_top_k (unmeasured)

## History
- 2026-11-18 b158: created from the Dynamic Cheatsheet repo study
