---
name: Longer answers scored higher under a lenient judge
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
  - {to: vary-what-should-not-matter-to-a-judge, as: mixed}
---
Under a lenient model judge, memory systems without a word-limit instruction gave longer answers and tended to score higher; answer length and score correlated moderately (rho = 0.64), not perfectly.

## Sources
- sources/repos/dial481__locomo-audit.md: results audit; word count alone does not explain the score differences

## History
- 2026-11-17 b121: created from the locomo-audit repo study
- 2026-11-17 f-b121: verifier b121 (log 16934): moved from measure-checker-on-a-panel (no panel of right and wrong candidates) to ablation-ladder: a missing word-limit instruction, not the memory system, raised scores
- 2026-11-19 b168: attached to vary-what-should-not-matter-to-a-judge as mixed (promotion pass): longer answers tended to score higher under a lenient judge, but length alone did not explain the differences
