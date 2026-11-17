---
name: A tester writing from intent missed an exact output contract
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence-}
---
An intent-only tester passed a skill 15/15 while the hidden oracle scored it 3/4: it used a 1% tolerance where the real test wanted 5 exact decimals. Later it failed a correct answer because its own estimate was off.

## Sources
- notes/items/arxiv-org-abs-2604-01687.md: CoEvoSkills App. C, case observations

## History
- 2026-11-16 b51: created from CoEvoSkills
