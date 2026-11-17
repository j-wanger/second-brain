---
name: A model reviewer rule leaked; a later agent PR reintroduced the forbidden pattern widely
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
  - {to: deterministic-baseline-first, as: evidence+}
---
In one repo, a model reviewer rule did not hold: a later agent pull request reintroduced test names the rule forbids, widely, and the rule's own example was wrong.

## Sources
- notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md: PR #70 and PR #71 of the example repo; one observation; the review gate was soft, since the PR opened anyway

## History
- 2026-11-16 b41: created from the Orca reviewer-gates post
- 2026-11-16 f-b41: "checked on every task" dropped (verifier b41, log 5561): reviewers are filtered by file regex and picked by a model, so the source never says the rule ran on that PR
