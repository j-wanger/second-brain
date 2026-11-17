---
name: Answering a few test questions raised pass@1 under a simulated user
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
Under a simulated user on MBPP and HumanEval across seven models, up to 5 answered test questions raised pass@1 by about 45.7 points with outputs, pass-fail within 9 points of that; the code's oracle pruning may inflate these figures.

## Sources
- notes/items/arxiv-org-abs-2404-10100.md: simulated user is the reference implementation, an upper bound; the note reads the code: pruning never removes code passing the hidden tests, and the Output branch prunes with the original rejected test (unverified whether the paper's runs used it)

## History
- 2026-11-16 b49: created from TiCoder
- 2026-11-16 f-b49: statement and Sources line carry the note's code caveat (verifier b49, log 7334): oracle pruning may inflate the figures
