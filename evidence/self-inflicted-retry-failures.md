---
name: Retry loops caused a share of the failures they retried
aliases: [rerun ping-pong]
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Two waiters rerunning every cancel cancelled each other: five attempts in four minutes, both rerun budgets spent, then a real capacity cancel found none left. Of 19 cancelled attempts, ten were supersession, four caused by the waiters' own reruns.

## Sources
- notes/items/docs-github-com-en-actions-writing-workflows-choosing-what-your-workflow-does-co.md: one repo over about nine days; nine cancels were runners not acquired; the causal link is partly inferred from poll timing

## History
- 2026-11-16 b7: created from the GitHub Actions concurrency docs
