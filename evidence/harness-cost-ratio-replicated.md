---
name: A harness cost ratio replicated on a new task sample
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: record-harness-version, as: evidence+}
---
Replicating a harness cost study on a different 30-task sample, one harness cost 1.72x another on the same model (published: 1.81x), was costlier on 27 of 30 tasks, and scored 6.7 points lower.

## Sources
- sources/repos/rbartoli__harnesstax-replication.md: README.md; subscriptions rather than API keys, the paper's price schedule unpublished; descriptive at n = 30 with no confirmatory test

## History
- 2026-11-18 b151: created from the harnesstax-replication repo study
