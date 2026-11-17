---
name: A model judge's severity scores for review comments were near random
kind: finding
attached_to:
  - {to: confidence-from-outcome-records, as: evidence+}
---
A second model call scoring each review comment with its diff for severity from 1 to 10, dropping anything under 7, gave scores the authors called nearly random, and the extra call made reviews slow.

## Sources
- notes/items/greptile-com-blog-make-llms-shut-up.md: Greptile's vendor post, attempt 2; no numbers; current docs still have a model assign severity under a team-set strictness, so this may not be their final word (the note's inference)

## History
- 2026-11-17 b83: created from Greptile's post on cutting reviewer nits
