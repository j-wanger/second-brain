---
name: One evaluation server is the only path to a score
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
  - {to: holdout-matches-the-claim, as: technique}
---
Make one evaluation server the only path to a score for every optimizer, autonomous agents included: it enforces the budget, returning HTTP 429 when spent, shows agents train and validation as one pool, and never serves the test split.

## Sources
- sources/repos/gepa-ai__gepa.md: src/gepa/oa/eval_server.py and engines/autoresearch.py; unmeasured

## History
- 2026-11-17 b127: created from the GEPA repo study
