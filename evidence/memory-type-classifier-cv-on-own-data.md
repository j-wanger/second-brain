---
status: dropped
dropped_why: "verifier b154, log 20542: an in-distribution score with no held-out comparison measures nothing for or against the idea; it is an instance of the practice holdout-matches-the-claim warns against, now an Implementations line there"
name: "The shipped memory-type classifier was scored only on its own training data"
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
A shipped memory-type classifier reports macro-F1 0.88 (constraint F1 0.92) from 5-fold cross-validation on its own training set; the skill using it was not A/B tested on live sessions.

## Sources
- sources/repos/searchsim-org__knowledge-triage-skill.md: README.md; cross-validation on the training set only

## History
- 2026-11-18 b154: created from the knowledge-triage skill repo study; a score as general as its data, not as the claim
- 2026-11-18 f-b154: dropped (verifier b154, log 20542: an in-distribution score with no held-out comparison measures nothing for or against the idea; it is an instance of the practice holdout-matches-the-claim warns against, now an Implementations line there)
