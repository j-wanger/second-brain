---
name: Score deliberately wrong answers with the unchanged judge
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Generate a wrong answer for every question in two styles, a near fact shift and vague but on topic, and score them with the judge prompt unchanged. Wrong answers should score near zero.

## Sources
- notes/items/dev-to-penfieldlabs-we-audited-locomo-64-of-the-answer-key-is-wrong-and-the-judg.md: ap-baseline/ loads the original judge prompt at run time, hash-checked against the published one
- sources/repos/dial481__locomo-audit.md: repo study: the adversarial baseline should score near 0% if the judge works

## History
- 2026-11-16 b20: created from the LoCoMo audit post
- 2026-11-17 b121: Sources line from the locomo-audit repo study
