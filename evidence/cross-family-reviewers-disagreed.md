---
name: "Reviewers from two model families mostly disagreed"
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
In one fleet, reviewers from two model families disagreed in 11 of 14 designed blind pairs and 28 of 40 concurrent pairs (70 %); reject rates were 80 %, 27 % and 10 % by family over 2,075 runs.

## Sources
- sources/repos/saphan-ai__proven.md: Proven hackathon/planning/answers/README.md and test/corpus/PROVENANCE.md; first count (31 of 41) corrected by hand; record counts from regexes, noisy; no task difficulty control

## History
- 2026-11-18 b154: created from the Proven repo study
- 2026-11-19 b170: moved from measure-checker-on-a-panel to union-of-checkers-catches-more (consolidation): reviewers built differently (model families) reached different verdicts on the same work, the differently-built-checkers-miss-different-cases claim, beside its sibling rejecting-reviewer-checked-other-ground from the same study; no reviewer was scored on a panel
