---
name: A planning skill raised its own workflow assertions at about 68% more tokens
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
With a planning skill, workflow assertions passed 96.7% (29/30) against 6.7% without, at about 68% more tokens and 17% more time; the assertions test conformance to the skill's own file pattern, not planning ability.

## Sources
- sources/repos/OthmanAdi__planning-with-files.md: docs/evals.md; 5 evals, one run per arm, one model, author-run

## History
- 2026-11-17 b101: created from the planning-with-files repo study
