---
name: Reducer recall swung by over 30 points across 5-6 case splits
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On dev, holdout and stress splits of 5-6 cases, one log reducer's signal recall ran 63.3%, 93.1%, 100.0% and another's 73.3%, 48.8%, 39.2%, while grep stayed within 3.6 points; one flipped case can shift a macro metric 17-25 points.

## Sources
- sources/repos/eyuansu62__LogDx.md: legacy 16-case corpus, superseded; the stress split is intentionally adversarial, and the authors read a 20-point gap as brittleness, not automatic failure

## History
- 2026-11-23 b179: created from LogDx note item 13 (measurement lens)
- 2026-11-23 f-b179: verifier b179: last clause restored to the authors' 'can shift' bound, not an observed shift
