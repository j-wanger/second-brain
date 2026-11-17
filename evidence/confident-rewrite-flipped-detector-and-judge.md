---
name: Rewording a failure to sound confident flipped detector and judge
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Rewriting a failed run's message to sound confident flipped both a text detector and a model judge on 20 to 25% of cases.

## Sources
- notes/items/arxiv-org-abs-2606-09863.md: appendix H

## History
- 2026-11-16 b62: created, from arXiv 2606.09863
- 2026-11-16 f-b62: evidence- on deterministic-baseline-first removed (verifier b62, log 9619): the rewrite fooled the text detector and the model judge alike, so it shows nothing about code doing worse than model judgment
