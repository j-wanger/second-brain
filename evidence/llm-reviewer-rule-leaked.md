---
name: A model reviewer rule leaked; a later agent PR reintroduced the forbidden pattern widely
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
  - {to: deterministic-baseline-first, as: evidence+}
---
In one repo, a model reviewer rule checked on every task did not hold: a later agent pull request reintroduced test names the rule forbids, widely, and the rule's own example was wrong.

## Sources
- notes/items/alexitc-com-blog-2026-11-02-trading-speed-for-correctness-with-claude.md: PR #70 and PR #71 of the example repo; one observation; the review gate was soft, since the PR opened anyway

## History
- 2026-11-16 b41: created from the Orca reviewer-gates post
